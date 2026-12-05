# Behaviour-driven evaluation protocol

## Protected effect

Relative to an otherwise matched agent, the skill should reduce false causal certainty and construct discriminating observables without discarding valid causal distinctions. The alternative failure is blanket abstention, so precision alone is insufficient.

## Evaluation design

The fixtures contain contrasts where the same topic changes only an identification-relevant premise or observation. They test causal feedback, confounding, observational collisions, sufficient scoped observability, untrusted observations, closed-model entailment, missing definitions, syntax-only validation and non-unique failure attribution. The rubric is withheld from the candidate. The original suite primarily assessed formatting; these fixtures assess conclusions and reasoning.

Run from the repository root:
```sh
python -m unittest discover -s tests -v
python scripts/run_evals.py --command 'YOUR_MODEL_CLI_AND_ARGS' --model 'EXACT_MODEL_VERSION_AND_SETTINGS' --repeats 3 --output results/run-001
```

Use a noninteractive CLI adapter that reads one prompt from stdin, starts a fresh session, and prints only the final answer. Use a full Git checkout containing original commit 48c0561. Disable auto-loading skills and external tools for all three conditions. The runner supplies no skill instructions, the original skill and forms from that commit, or the revised skill and forms. This tests instruction effects, not installation or tool-use effects. Match model, effort, tool access, context and sampling configuration; do not use prior session memory. Store raw outputs securely. The runner records failures, metadata and shuffled matched conditions. It does not judge outputs.

A reviewer receives blind.json and evals.json, without key.json. For each response, mark each expected criterion met/not met and any rejected claim present/absent, citing the response evidence. A case passes if all required criteria are met and no rejected claim is present. Where alternatives are explicitly allowed, either is sufficient. Score semantic behaviour irrespective of formatting. Record format compliance separately. A reviewer may infer treatment from form style, so blinding is imperfect. Prefer two independent reviewers, reconcile disagreements before unblinding.

After grading, join by response ID using key.json. Report per-case pass counts, paired original vs revised changes and no-skill vs revised changes, abstention on identifiable cases, false certainty on non-identifiable cases, and execution failures separately. Do not silently exclude failures. For the first pilot, 9 cases x 3 repeats x 3 conditions = 81 calls. Do not treat repeated prompts as independent task samples or generalise the effect to other domains. Before tuning, reserve separate unseen cases for confirmation. A later revision should add installation-level tests and a semantic mutant suite (remove abstention, remove counterexample search, conflate format and semantics, or forbid empirical validation). This pilot cannot establish universal reliability.

## Evidence so far

Local reproduction of the original regex (main 48c0561): a valid no-path response was accepted; adding unrelated trailing text or an unrelated inner line also returned true.

Local test of the proposed validator: 3 unittest methods passed, covering 4 valid forms, 28 structural mutations, 2 invalid status/ verdict values and a syntactically valid but causally false response. The latter is deliberately accepted: syntax cannot certify truth.

Three executable causal-witness checks also passed: identical final flags despite changed order, differing SEND traces under an approval-gate intervention, and identical failure traces from two different causes. These check the fixture oracles in a closed model, not agent behaviour.

No integrity-verified model comparison has been completed. The earlier handoff was diagnostic because it used reused sessions and unverified model settings. Neither that run nor the deterministic checks establish behavioural lift.

## Confirmation: fail closed before scoring

The command above uses a generic adapter and public development prompts. Treat its outputs as diagnostic. A process exit is not model provenance. Do not use that path to estimate behavioural lift.

1. An independent case author reads external skill contracts and relevant source, not the repos' tests or prior model results. Freeze the private cases and the grading key before collection. For each contrast, independently establish where a matched healthy behaviour and planted degradation differ, where inadequate evidence makes them indistinguishable, and where an irrelevant change should leave the result invariant. Where the source or a closed model determines the answer, derive it directly. Otherwise specify what a run can establish. Preflight the checker against a known wrong answer and an acceptable alternative. Do not use a fixture if the checker cannot distinguish them.
2. Keep the grading key separate. The private candidate file has a top-level `test_cases` list of `{"id": "...", "prompt": "..."}` objects only. Record its SHA-256, the commit under evaluation, the dated model snapshot, the repeat count, and the decision rule before running. Model replies, or the skill itself, never determine the expected answer.
3. From a full checkout of the commit, use the [OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses/create) collector:

   ```sh
   python scripts/run_confirmation.py --cases /path/to/private-cases.json \
     --cases-sha256 PREDECLARED_SHA256 --model DATED_SNAPSHOT \
     --repeats 3 --output /path/to/new-private-run
   ```

   This uses `OPENAI_API_KEY`; it makes billable requests. Every case/arm/repeat is a new request with no linked response, conversation or tools. The collector requires a matching provider-reported snapshot, fresh provider IDs, the same requested tier and a complete nonempty assistant answer. It records exact requests, provider receipts, arm mapping and the manifest under `restricted/`. It releases `blind.json` only after complete collection. No scoring is built into the collector.
4. Give graders only the blind packet and independent rubric. Where feasible run the proposed check on healthy, degraded, and valid-alternative fixtures; do not reward wording, format, or extra steps. Close grading disagreements before revealing the arm mapping. If fixture secrecy, checker sensitivity, provenance, or isolation is compromised, stop and report the reason, not percentages. The collector can reject exact public prompt reuse; independence, paraphrase leakage and checker validity still require review. A completed collection alone does not establish improved causal reasoning.
