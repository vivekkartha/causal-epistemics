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

## Test Generation Form

```
Protected behaviour: [causal effect]
Degrading intervention: do([specific action that breaks the behaviour])
Distinguishing observable: [what differs between do(healthy) and do(degraded)]
Test: [prompt or input that triggers the skill] → expect [observable only under healthy]
```

A test is valid only if the degrading intervention is the smallest one that still produces a different observable.