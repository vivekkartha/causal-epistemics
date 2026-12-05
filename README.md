[![skills.sh](https://skills.sh/b/vivekkartha/causal-epistemics)](https://skills.sh/vivekkartha/causal-epistemics)

# Causal Epistemics

A skill that keeps principle and benchmark evaluation inside identifiable causal effects.

It only accepts four output shapes: a concrete causal path, an explicit “no path found”, a benchmark observability check, or a behaviour-driven test. Anything else is invalid.

## Install

```bash
npx skills add vivekkartha/causal-epistemics
```

This installs the skill into your project for supported agents (Claude Code, Cursor, Codex, etc.). Once installed, ask the agent to generate behaviour-driven evals for another skill.

### How to generate reliable evals for another skill

In a conversation where this skill is loaded and the target skill's files are in context (or attached), use:

> Analyse the SKILL.md in this repo and write behaviour-driven evals that isolate its protected behaviour. The distinguishing observable must be entailed by the causal structure so that running the eval is unnecessary.

The skill will read the target, extract the protected causal effect, and emit only the Eval Generation Form. If it cannot entail the observable without execution, it will return the terminal “no path” form instead.

### Typical prompts

- Can “always write it down” create the confusion it tries to prevent?
- Does this approval-before-send check still pass when the agent sends without approval?
- Write behaviour-driven evals for another skill so that the protected behaviour is isolated by construction.

## Flow

![Flow](flow.svg)

User asks about a principle or benchmark  
→ Skill triggers  
→ Generate candidate output matching a form in references/forms.md  
→ Run scripts/validate_output.py  
→ If invalid, regenerate; if valid, return the form

## What a pass means

A pass means the observables distinguished the protected causal effect from the degraded alternatives that were tried. It does not mean the behaviour is safe in every context. Needing to execute the eval to trust it is a red flag that the causal analysis was incomplete.

## Files

- `SKILL.md` — trigger and the single rule
- `references/forms.md` — the only allowed output templates
- `scripts/validate_output.py` — rejects anything that does not match
- `evals/` — test cases that check the output shape

The structure removes the option to invent process steps or post-hoc filters.