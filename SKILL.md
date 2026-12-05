---
name: causal-epistemics
description: "Evaluate principles and benchmarks using causal epistemics, and write behaviour-driven evals for other skills that isolate genuine regressions. Use when analyzing whether a principle produces the outcome it aims to prevent, checking if tests isolate protected behaviour, or generating causal evals for a skill. Outputs only rigid forms or explicit terminal states. Execution of an eval is treated as a red flag that the causal analysis was incomplete."
type: workflow
lifecycle: active
---

# Causal Epistemics

Output must match one of the forms in [references/forms.md](references/forms.md) exactly.

After generating, pipe the response through `scripts/validate_output.py`. If it returns invalid, discard and regenerate until it passes.

No other text is allowed.