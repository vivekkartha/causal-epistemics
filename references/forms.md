# Admissible Output Forms

These are the only two valid outputs. Any other text makes the response invalid.

## Form A: Causal Path Identified

```
DAG:
- Action licensed by principle: [variable]
- Change produced: [variable]
- Feedback into future application: [variable or none]

Intervention that isolates the destroyer:
do([action]) vs do(not [action]) changes [feedback variable]

Counterforce that interrupts harmful path while preserving benefit:
[specific intervention or none]
```

## Form B: No Path Identified

```
No causal path identified.
Variables examined: [list]
No intervention found that alters conditions or effectiveness of the principle.
```

## Benchmark Form

```
Observables: [list]
Smallest intervention that makes degraded behaviour match healthy observables: [do(...) or none]
If none: current evidence isolates the protected effect.
If exists: observables insufficient.
```

## Eval Generation Form

```
Target skill: [name]
Protected behaviour: [causal effect the skill must produce]
Analysis: [what the skill changes that a non-skill does not]
Degrading intervention: do([smallest change that breaks the protected behaviour])
Distinguishing observable: [difference that appears only under the intervention]
Eval: [exact prompt] → expect [observable only when healthy]
Epistemic status: If this eval must be executed to confirm reliability, the analysis is incomplete.
```

The eval is reliable only when the distinguishing observable is entailed by the causal structure. Execution is diagnostic of incomplete analysis, not of the skill.