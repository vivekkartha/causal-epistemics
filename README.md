# Causal Epistemics

A skill for evaluating whether principles undermine their purpose and whether benchmarks actually distinguish protected behaviour from degradation.

The aim is causal discrimination, not ritualistic testing or proof by output formatting. A test can be theoretically discriminating under stated assumptions while actual agent reliability remains empirical.

## Install

```bash
npx skills add vivekkartha/causal-epistemics
```

Supported agent environments can load the skill. Example: "Analyse the target SKILL.md and design a behaviour-driven eval that distinguishes healthy behaviour from a specific degradation. State the assumptions and uncertainty."

Other examples:
- Can mandatory documentation create the confusion it aims to prevent?
- Does an approval-before-send benchmark still pass when sending precedes approval?
- What evidence would distinguish a real regression from a change in output style?

The four output forms express a causal path, a scoped no-path conclusion, a benchmark verdict, or an eval design. The validator checks the envelope, not causal validity. A no-path conclusion is not proof that no causal path exists.

## Evaluation

See [evaluation protocol](evals/PROTOCOL.md) for the behavioural fixtures, baseline comparison, grading approach and current evidence.

```sh
python -m unittest discover -s tests -v
```

This checks the validator's format contract, not agent reasoning. Model A/B evidence is pending.

## Files

- SKILL.md: causal reasoning instructions
- references/forms.md: output envelopes
- scripts/validate_output.py: envelope validator
- evals/evals.json: behavioural fixtures and independent rubrics
- evals/triggers.json: trigger examples
- scripts/run_evals.py: matched model response collection
- tests/test_contract.py: deterministic validator mutation tests
