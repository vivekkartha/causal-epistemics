---
name: causal-epistemics
description: "Evaluate principles and benchmarks using causal epistemics, and write behaviour-driven evals for other skills that isolate genuine regressions. Use when analyzing whether a principle produces the outcome it aims to prevent, checking if tests isolate protected behaviour, or generating causal evals for a skill. Outputs only rigid forms or explicit terminal states. Execution of an eval is treated as a red flag that the causal analysis was incomplete."
type: workflow
lifecycle: active
---

# Causal Epistemics

## Epistemic Commitments

This skill uses the interventionist semantics of Pearl (do-calculus). An effect is admissible only if it is identifiable under the following assumptions:

- Causal Markov condition: every variable is independent of its non-effects given its direct causes.
- Faithfulness: every conditional independence in the distribution is entailed by the graph.
- Acyclicity of the relevant subgraph (or an explicit cyclic model with stated equations).
- The intervention is atomic and the target variable is not fixed by a common cause outside the graph.

A claim is false if any of these fail, or if the distinguishing observable is not a consequence of the do-expression under the stated graph. No other justification is accepted.

## Procedure

When the user asks to generate evals for another skill and the target SKILL.md (or repo files) are accessible:

1. Read the target skill's frontmatter and body.
2. Identify the protected behaviour as the causal effect the skill is required to produce (the change that would not occur without it).
3. Name the smallest intervention that removes that effect.
4. State the observable that differs only under that intervention.
5. Output only the Eval Generation Form from references/forms.md.

If the distinguishing observable is not entailed by the structure under the commitments above, output Form B instead. Execution of any generated eval is a red flag that step 2–4 were incomplete.

For all other requests, output must match one of the forms in [references/forms.md](references/forms.md) exactly.

After generating, pipe the response through `scripts/validate_output.py`. If it returns invalid, discard and regenerate until it passes.

No other text is allowed.