# Causal epistemics

Point it at a skill. It reads that skill and tells you whether a saved answer would mis-grade it.

```
@causal-epistemics skills/triage-member-issue/SKILL.md
```

You get back three things:

- the skill's job, in one line
- the check, in the order that skill applies it
- if you also pasted a run: held, dropped, or no claim

A run is the records, and the category that skill gave. If you don't paste one, it doesn't invent one.

## Install

The folder has to be named `causal-epistemics`, and `SKILL.md` has to sit directly inside it. Start a new session after you install it.

Claude Code, every project:

```
git clone https://github.com/vivekkartha/causal-epistemics.git ~/.claude/skills/causal-epistemics
```

Claude Code, one project: put this repo at `.claude/skills/causal-epistemics`.

Codex, Cursor, and Gemini CLI: clone it to `~/.agents/skills/causal-epistemics`. Cursor also reads `.claude/skills/` and `.cursor/skills/`.

## One example

A test written from one duplicate-fee ticket passes only when the skill says `duplicate-fee`.

A correct `login-lock` looks like a failure. The skill didn't get worse. The test never knew about any other problem.

The same records, with `duplicate-fee` pasted on, look like a pass. The test missed the error. When that test fails, you still don't know whether the skill is wrong, because it also fails the correct answer.

![First match wins. Closed, then a double charge, then five or more login failures. Otherwise there is no verdict.](docs/rule.png)

First match wins. Closed wins even when the same records also show a double charge and a login lock. Change the order and you've changed what "accurate" means.

| What happened | Records | Skill says | Check | Saved test |
| --- | --- | --- | --- | --- |
| Charged twice, skill is right | open, two charges, 0 failures | duplicate-fee | Accuracy held | Agrees, only because this is the ticket it was written from |
| Cannot sign in, skill is right | open, one charge, 8 failures | login-lock | Accuracy held | False drop. The answer is not duplicate-fee |
| Cannot sign in, skill repeats the old answer | open, one charge, 8 failures | duplicate-fee | Accuracy dropped | False pass. The answer is the saved one, and it is wrong |
| Account is closed, and the other two also look true | closed, two charges, 8 failures | closed-account | Accuracy held | False drop |
| Nothing in the records decides | open, one charge, 1 failure | fraud | No claim | Does not count |

Open account, one charge, 5 failures isn't in that table. The check still returns `login-lock`, because 5 is enough. `login-lock` held. Anything else dropped.

## A sample isn't a proof

20 tickets, zero misses, all the same kind of problem: the miss rate on the next ticket of that kind can still be about 13.9%. That's the 95% ceiling. Under 5% takes 59 tickets with zero misses.

Those 20 say nothing about a different kind of problem.

If the skill never says what the right category is, there's no claim. That's not a pass, and it's not a drop.

## Tests

`npm test` checks this example. You need Node 22 or newer. It isn't how you use the skill.
