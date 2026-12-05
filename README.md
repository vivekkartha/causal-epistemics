# Causal Epistemics

A skill for evaluating whether principles undermine their purpose and whether benchmarks actually distinguish protected behaviour from degradation.

The aim is causal discrimination, not ritualistic testing or proof by output formatting. A test can be theoretically discriminating under stated assumptions while actual agent reliability remains empirical.

## Guiding principle

**Claim only what the evidence can distinguish.** Accuracy outranks a passing test, a complete template, or a confident answer.

Start with the behaviour or effect at stake and a credible alternative. Ask which minimal change or observation would separate them, and state what must stay fixed. If both can still produce the same evidence, say what cannot be identified and what would resolve it. If the evidence does distinguish them, make that claim without unnecessary abstention. Let the remaining uncertainty determine the next question, not the output form.

A closed model can establish a distinction under its assumptions. A run can show what an implementation did under observed conditions. Neither a valid output envelope nor a green result can extend either claim beyond its evidence.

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

The unit tests check the validator's output format and causal witnesses in small, closed models. The checked-in prompts are development probes, not independent evidence that the skill improves agent judgment. No independent behavioural lift has been established. The [external workbook witness](evals/external/README.md) demonstrates how to verify a behavioural contrast without grading a model answer.

### What would count as validation

Use fresh, private cases drawn from external skills' behaviour contracts, not their existing tests. Define the expected difference from the causal setup before seeing model answers. Where possible, execute the proposed check against a known-good implementation, a planted behavioural regression, and a valid alternative. Include a case where the available observations cannot distinguish the two, so blanket certainty and blanket abstention both fail.

Compare the frozen revision with the original and no skill on the same verified model settings, with a fresh session per case. Preserve the exact prompts, raw responses and actual runner provenance. If a rubric or condition leaks, the checker cannot distinguish a known fault from healthy behaviour, or isolation and model settings cannot be verified, stop and report the blocker. Do not report an improvement score from that run. This is the acceptance standard, not a claim that the current collector enforces it.

## Files

- SKILL.md: causal reasoning instructions
- references/forms.md: output envelopes
- scripts/validate_output.py: envelope validator
- evals/evals.json: development prompts and grading rubrics
- evals/triggers.json: trigger examples
- scripts/run_evals.py: diagnostic model response collection
- scripts/run_confirmation.py: fail-closed collection for independently prepared holdouts
- tests/test_contract.py: deterministic validator mutation tests
- tests/test_causal_witnesses.py: causal witnesses in small, closed models
