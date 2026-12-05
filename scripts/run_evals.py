#!/usr/bin/env python3
"""Collect diagnostic responses only; adapter isolation and model are not verified."""
import argparse
import hashlib
import json
import random
import shlex
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL_REF = "48c0561f65f63698f0404d9febe9bfb75db6bb5f"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--command", required=True, help="Fresh model invocation per call; reads prompt on stdin, returns answer on stdout")
    parser.add_argument("--model", required=True, help="Record exact model/version/settings")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--timeout", type=int, default=120)
    args = parser.parse_args()
    if args.repeats < 1 or args.timeout < 1:
        parser.error("repeats and timeout must be positive")
    cases = json.loads((ROOT / "evals/evals.json").read_text())["test_cases"]
    skill = (ROOT / "SKILL.md").read_text() + "\n" + (ROOT / "references/forms.md").read_text()
    original = "\n".join(subprocess.check_output(["git", "show", f"{ORIGINAL_REF}:{path}"], cwd=ROOT, text=True) for path in ("SKILL.md", "references/forms.md"))
    conditions = {"baseline": "", "original": original, "skill": skill}
    jobs = [(case, condition, repeat) for case in cases for condition in conditions for repeat in range(args.repeats)]
    random.Random(args.seed).shuffle(jobs)
    args.output.mkdir(parents=True, exist_ok=False)
    key, blind = [], []
    for i, (case, condition, repeat) in enumerate(jobs):
        prefix = "Respond to the task from the information provided. This is a prompt-only evaluation; external tools are unavailable.\n\n"
        instructions = conditions[condition]
        prompt = prefix + (instructions + "\n\n" if instructions else "") + "User task:\n" + case["prompt"]
        try:
            result = subprocess.run(shlex.split(args.command), input=prompt, text=True, capture_output=True, timeout=args.timeout, cwd=ROOT)
            output, error, code = result.stdout, result.stderr, result.returncode
        except subprocess.TimeoutExpired:
            output, error, code = "", "timeout", -1
        ident = f"response-{i:04d}"
        blind.append({"id": ident, "case": case["id"], "prompt": case["prompt"], "response": output, "execution_ok": code == 0 and bool(output.strip())})
        key.append({"id": ident, "condition": condition, "repeat": repeat, "returncode": code, "stderr": error})
        # Persist after each invocation, including failures.
        (args.output / "blind.json").write_text(json.dumps(blind, indent=2))
        (args.output / "key.json").write_text(json.dumps(key, indent=2))
    metadata = {"run_type": "diagnostic", "model_verified": False, "declared_model": args.model, "repeats": args.repeats, "seed": args.seed, "skill_sha256": hashlib.sha256(skill.encode()).hexdigest(), "original_ref": ORIGINAL_REF, "original_sha256": hashlib.sha256(original.encode()).hexdigest(), "cases_sha256": hashlib.sha256((ROOT / "evals/evals.json").read_bytes()).hexdigest(), "command": args.command}
    (args.output / "metadata.json").write_text(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
