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

No model comparison run has been completed. The semantic cases and grading protocol are a design, not measured performance. The initial evidence is solely about the format contract. 
