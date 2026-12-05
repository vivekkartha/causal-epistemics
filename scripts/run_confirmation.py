#!/usr/bin/env python3
"""Collect a private holdout on a verified model snapshot; never score it."""
import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import urllib.error
import urllib.request
import uuid
from pathlib import Path

from run_evals import ORIGINAL_REF, ROOT

ENDPOINT = "https://api.openai.com/v1/responses"
WRAPPER = "Answer using only the task and supplied facts. No external tools are available."


class InvalidRun(Exception):
    """Evidence integrity is not established."""


def digest(value):
    return hashlib.sha256(value).hexdigest()


def write(path, value):
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pending.replace(path)


def read_cases(path, expected_sha, public_path):
    data = path.read_bytes()
    if digest(data) != expected_sha:
        raise InvalidRun("holdout hash does not match the predeclared hash")
    private = json.loads(data)["test_cases"]
    public = json.loads(public_path.read_bytes())["test_cases"]
    normalize = lambda text: " ".join(text.casefold().split())
    prior = {normalize(case["prompt"]) for case in public}
    ids = set()
    if not isinstance(private, list) or not private:
        raise InvalidRun("holdout is empty or malformed")
    for case in private:
        if (not isinstance(case, dict) or set(case) != {"id", "prompt"} or
                any(not isinstance(value, str) or not value.strip() for value in case.values())):
            raise InvalidRun("candidate cases must contain only a nonempty id and prompt")
        prompt = normalize(case["prompt"])
        if case["id"] in ids or prompt in prior:
            raise InvalidRun("duplicate case id or reused prompt")
        ids.add(case["id"])
        prior.add(prompt)
    return private


def make_request(model, instructions, prompt, limit):
    return {
        "model": model, "store": False, "tools": [], "max_output_tokens": limit,
        "instructions": WRAPPER + ("\n\n" + instructions if instructions else ""),
        "input": [{"role": "user", "content": prompt}], "service_tier": "default",
    }


def observed_answer(receipt, requested, seen):
    if receipt.get("model") != requested:
        raise InvalidRun("provider did not return the pinned snapshot")
    rid = receipt.get("id")
    if not isinstance(rid, str) or not rid.startswith("resp_") or rid in seen:
        raise InvalidRun("provider response id absent or reused")
    if (receipt.get("previous_response_id") is not None or receipt.get("conversation") is not None or
            receipt.get("status") != "completed" or receipt.get("error") is not None or
            receipt.get("incomplete_details") is not None or receipt.get("service_tier") != "default"):
        raise InvalidRun("provider did not return a completed stateless response on the default tier")
    messages = receipt.get("output", [])
    if not isinstance(messages, list) or any(not isinstance(item, dict) for item in messages):
        raise InvalidRun("malformed provider output")
    if any(item.get("type") not in {"reasoning", "message"} for item in messages):
        raise InvalidRun("provider returned unexpected output, including possible tool activity")
    parts = [p for m in messages if m.get("type") == "message" and m.get("role") == "assistant"
             for p in m.get("content", [])]
    if any(not isinstance(part, dict) or part.get("type") != "output_text" or
           not isinstance(part.get("text"), str) for part in parts):
        raise InvalidRun("refusal or unexpected assistant response format")
    answer = "\n".join(part["text"] for part in parts)
    if not answer.strip():
        raise InvalidRun("empty assistant answer")
    seen.add(rid)
    return answer


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def call_provider(payload, key, timeout):
    request = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(), method="POST",
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    opener = urllib.request.build_opener(_NoRedirect())
    try:
        with opener.open(request, timeout=timeout) as response:
            return {"request_id": response.headers.get("x-request-id"), "response": json.load(response)}
    except urllib.error.HTTPError as error:
        raise InvalidRun(f"provider HTTP {error.code}; request {error.headers.get('x-request-id')}") from None


def collect(cases, arms, directory, model, limit, repeats, seed, metadata, invoke):
    directory.mkdir(mode=0o700, parents=True, exist_ok=False)
    evidence = directory / "restricted"
    evidence.mkdir(mode=0o700)
    jobs = [(case, arm, repeat) for case in cases for arm in arms for repeat in range(1, repeats + 1)]
    expected_arms = {"baseline", "original", "revised"}
    if set(arms) != expected_arms:
        raise InvalidRun("expected three exact conditions")
    random.Random(seed).shuffle(jobs)
    seen, provider_requests = set(), set()
    key, blind = [], []
    state = dict(metadata, model=model, seed=seed, max_output_tokens=limit, repeats=repeats,
                 planned=len(jobs), captured=0, status="incomplete")
    write(evidence / "manifest.json", state)
    try:
        for case, arm, repeat in jobs:
            uid = uuid.uuid4().hex
            payload = make_request(model, arms[arm], case["prompt"], limit)
            write(evidence / f"{uid}.request.json", payload)
            key.append({"id": uid, "case": case["id"], "arm": arm, "repeat": repeat})
            write(evidence / "key.json", key)
            receipt = invoke(payload)
            write(evidence / f"{uid}.receipt.json", receipt)
            request_id = receipt.get("request_id")
            if not isinstance(request_id, str) or not request_id.strip() or request_id in provider_requests:
                raise InvalidRun("provider HTTP request id absent or reused")
            answer = observed_answer(receipt["response"], model, seen)
            provider_requests.add(request_id)
            blind.append({"id": uid, "case": case["id"], "prompt": case["prompt"], "response": answer})
            state["captured"] = len(blind)
            write(evidence / "manifest.json", state)
    except (InvalidRun, OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        message = str(error) if isinstance(error, InvalidRun) else type(error).__name__
        write(evidence / "manifest.json", dict(state, status="invalid", reason=message))
        raise InvalidRun(f"{message}; stopped after {len(blind)} validated answers; no grading packet") from error
    random.Random(seed + 1).shuffle(blind)
    write(evidence / "manifest.json", dict(state, status="collected", evidence="provider metadata; not a semantic verdict"))
    write(directory / "blind.json", blind)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cases", type=Path, required=True)
    p.add_argument("--cases-sha256", required=True)
    p.add_argument("--model", required=True, help="dated Responses API model snapshot; aliases are rejected")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--repeats", type=int, required=True)
    p.add_argument("--max-output-tokens", type=int, default=4096)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--timeout", type=int, default=120)
    args = p.parse_args()
    if not re.fullmatch(r"[\w.-]+-\d{4}-\d{2}-\d{2}", args.model, re.ASCII):
        p.error("--model must be a dated snapshot, not an alias")
    if min(args.repeats, args.timeout, args.max_output_tokens) < 1:
        p.error("repeats, timeout and max output tokens must be positive")
    if not (api_key := os.environ.get("OPENAI_API_KEY")):
        p.error("OPENAI_API_KEY is not configured; no model calls made")
    files = ("SKILL.md", "references/forms.md")
    def git(*cmd):
        return subprocess.check_output(["git", *cmd], cwd=ROOT, text=True, stderr=subprocess.DEVNULL)
    try:
        # Read the reviewed bytes from the commit, not from an uncommitted working tree.
        revision = git("rev-parse", "HEAD").strip()
        bundles = {"baseline": "", "original": "\n".join(git("show", f"{ORIGINAL_REF}:{f}") for f in files),
                   "revised": "\n".join(git("show", f"{revision}:{f}") for f in files)}
        cases = read_cases(args.cases, args.cases_sha256, ROOT / "evals/evals.json")
        collect(cases, bundles, args.output, args.model, args.max_output_tokens, args.repeats, args.seed,
                {"run_type": "isolated prompt-only", "provider": ENDPOINT, "revision": revision,
                 "original": ORIGINAL_REF, "holdout_sha256": args.cases_sha256,
                 "bundle_sha256": {k: digest(v.encode()) for k, v in bundles.items()}},
                lambda payload: call_provider(payload, api_key, args.timeout))
    except (InvalidRun, OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"Not scored: {error}", file=sys.stderr)
        return 1
    print("Collection complete. Grade blind.json independently before using the restricted key.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
