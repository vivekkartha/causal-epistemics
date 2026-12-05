---
name: causal-epistemics
description: "Evaluate principles and benchmarks using causal epistemics. Use when analyzing whether a principle produces the outcome it aims to prevent or when checking if behaviour-driven tests isolate genuine regressions. Outputs only identifiable causal questions or an explicit terminal state."
type: workflow
lifecycle: active
---

# Causal Epistemics

Admissible output is one of two forms only.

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

No other output is valid. Do not add process steps, rituals, score adjustments, or invented inversions.

## For Benchmarks

Replace Form A/B with:

```
Observables: [list]
Smallest intervention that makes degraded behaviour match healthy observables: [do(...) or none]
If none: current evidence isolates the protected effect.
If exists: observables insufficient.
```

Pass warrants only the above distinction.