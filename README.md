# Causal Epistemics

A skill that keeps principle and benchmark evaluation inside identifiable causal effects.

It only accepts four output shapes: a concrete causal path, an explicit “no path found”, a benchmark observability check, or a behaviour-driven test. Anything else is invalid.

## Usage

Drop the folder into your skills directory. It triggers on questions about principles producing the outcomes they exist to stop, or about whether a behaviour test actually isolates the protected behaviour.

Typical prompts:

- Can “always write it down” create the confusion it tries to prevent?
- Does this approval-before-send check still pass when the agent sends without approval?
- Write behaviour-driven evals for another skill so that the protected behaviour is isolated by construction.
- Generate an eval for the skill-creator skill that catches a regression in its output format.

## Flow

```mermaid
flowchart TD
    A[User asks about a principle or benchmark] --> B{Skill triggers}
    B --> C[Generate candidate output]
    C --> D[Run validate_output.py]
    D -->|valid| E[Return the form]
    D -->|invalid| C
```

## What a pass means

A pass means the observables distinguished the protected causal effect from the degraded alternatives that were tried. It does not mean the behaviour is safe in every context.

## Files

- `SKILL.md` — trigger and the single rule
- `references/forms.md` — the only allowed output templates
- `scripts/validate_output.py` — rejects anything that does not match
- `evals/` — test cases that check the output shape

The structure removes the option to invent process steps or post-hoc filters.