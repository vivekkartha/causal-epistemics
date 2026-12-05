# Causal Epistemics

A skill that keeps principle and benchmark evaluation inside identifiable causal effects.

It only accepts four output shapes: a concrete causal path, an explicit “no path found”, a benchmark observability check, or a behaviour-driven test. Anything else is invalid.

## Usage

Drop the folder into your skills directory. It triggers on questions about principles producing the outcomes they exist to stop, or about whether a behaviour test actually isolates the protected behaviour.

### How to generate reliable evals for another skill

In a conversation where this skill is loaded, use a prompt like:

> Write behaviour-driven evals for the [skill-name] skill that isolate its protected behaviour by construction. The eval must make execution unnecessary for confidence.

Or more specifically:

> Generate an eval for the skill-creator skill. Protected behaviour is producing a valid SKILL.md with correct frontmatter. Smallest degrading intervention should break the output format. Distinguish by the presence of the required YAML fields.

The skill will output only the rigid Eval Generation Form. If the form says the analysis is incomplete, refine the protected behaviour until the distinguishing observable is entailed without needing to run the eval.

### Typical prompts

- Can “always write it down” create the confusion it tries to prevent?
- Does this approval-before-send check still pass when the agent sends without approval?
- Write behaviour-driven evals for another skill so that the protected behaviour is isolated by construction.

## Flow

User asks about a principle or benchmark  
→ Skill triggers  
→ Generate candidate output matching a form in references/forms.md  
→ Run scripts/validate_output.py  
→ If invalid, regenerate; if valid, return the form

(Mermaid diagrams may not render on GitHub iOS; the text version above is the source of truth.)

## What a pass means

A pass means the observables distinguished the protected causal effect from the degraded alternatives that were tried. It does not mean the behaviour is safe in every context. Needing to execute the eval to trust it is a red flag that the causal analysis was incomplete.

## Files

- `SKILL.md` — trigger and the single rule
- `references/forms.md` — the only allowed output templates
- `scripts/validate_output.py` — rejects anything that does not match
- `evals/` — test cases that check the output shape

The structure removes the option to invent process steps or post-hoc filters.