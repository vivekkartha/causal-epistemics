---
name: causal-epistemics
description: "Evaluate principles and benchmarks using causal epistemics. Use when analyzing whether a principle produces the outcome it aims to prevent or when checking if behaviour-driven tests isolate genuine regressions. Outputs only identifiable causal questions or an explicit terminal state."
type: workflow
lifecycle: active
---

# Causal Epistemics

Output must match one of the forms in [references/forms.md](references/forms.md) exactly.

After generating, pipe the response through `scripts/validate_output.py`. If it returns invalid, discard and regenerate until it passes.

No other text is allowed.