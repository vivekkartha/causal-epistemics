# Causal epistemics

This is a skill you install in Claude Code, Codex, or Cursor. It checks whether a skill is still right when the problem changes.

A saved answer can't do that. You need a rule you can run on the records. The skill dropped in accuracy when its category and that rule disagree. A problem you never wrote down is still decided, as long as a rule fires. If no rule fires, there's no verdict — that's not a pass, and it's not a drop.

## Install

The folder has to be named `causal-epistemics`, and `SKILL.md` has to sit directly inside it. One extra nested folder and the agent won't see it. Start a new session after you install it. A new message in the old session isn't enough.

Claude Code, every project:

```
git clone https://github.com/vivekkartha/causal-epistemics.git ~/.claude/skills/causal-epistemics
```

Claude Code, one project: put this repo at `.claude/skills/causal-epistemics`.

Codex, Cursor, and Gemini CLI: clone it to `~/.agents/skills/causal-epistemics`. Cursor also reads `.claude/skills/` and `.cursor/skills/`.

In the new session you can ask for it with `/causal-epistemics`, or just ask whether a skill dropped in accuracy. The agent reads the description and loads it when the question matches.

## What you change

Replace `decide` in [src/lib/failtrue/engine.ts](src/lib/failtrue/engine.ts) with your real rule. Don't add a list of expected answers.

Here's what a saved answer gets wrong. The test only accepts `duplicate-fee`. The skill correctly says `login-lock`. The test calls that a failure. The skill didn't get worse. The test never knew about any other problem.

The rule below is a stand-in for a skill called `triage-member-issue`. It isn't your work skill.

This page covers five things:

- the rule
- how a ticket is scored
- five tickets
- what a pile of old tickets can tell you
- how to run it, and what it doesn't show

Let's take each in turn.

## The rule

Look at the records in this order. First match wins.

![The rule. First match wins. Closed, then a double charge, then five or more login failures. Otherwise there is no verdict.](docs/rule.png)

Closed wins even when the same records also show a double charge and a login lock. That order is part of the rule. Change the order and you've changed what "accurate" means.

## How a ticket is scored

Same category as the rule means accuracy held. A different category means it dropped. If the rule returns nothing, don't score the ticket.

![Score the skill against the rule. Same category means accuracy held. A different category means accuracy dropped. If the rule returns nothing, do not score the ticket.](docs/score.png)

## Five tickets

We wrote the saved test on the right from one duplicate-fee ticket. It passes only when the skill says `duplicate-fee`.

| What happened | Records | Skill says | Rule | Saved test |
| --- | --- | --- | --- | --- |
| Charged twice, skill is right | open, two charges, 0 failures | duplicate-fee | Accuracy held | Agrees, only because this is the ticket it was written from |
| Cannot sign in, skill is right | open, one charge, 8 failures | login-lock | Accuracy held | False drop. The answer is not duplicate-fee |
| Cannot sign in, skill repeats the old answer | open, one charge, 8 failures | duplicate-fee | Accuracy dropped | False pass. The answer is the saved one, and it is wrong |
| Account is closed, and the other two also look true | closed, two charges, 8 failures | closed-account | Accuracy held | False drop |
| Nothing in the records decides | open, one charge, 1 failure | fraud | No claim | Does not count |

### A correct login lock isn't a drop

Records:

- account status: open
- same auth charged: once
- login failures: 8

The rule skips "closed", skips "charged twice", and stops on 8 failures. It returns `login-lock`. The skill said `login-lock`. Accuracy held.

The saved test fails, because the answer isn't `duplicate-fee`. That failure is the test being wrong.

### The same login, with the old answer pasted on

Same records. The skill says `duplicate-fee`.

The rule still returns `login-lock`. Accuracy dropped.

The saved test passes, because it was only looking for `duplicate-fee`. It missed the error. It would also have failed the correct answer above, so when it fails you still don't know whether the skill is wrong.

### Closed comes first

The records say the account is closed, the same auth was charged twice, and there were 8 login failures. All three lines of the rule could fire. The first one wins, so the category is `closed-account`. A skill that says `duplicate-fee` here has dropped, even though a double charge is sitting in the records.

### Nothing to score

The records say the account is open, one charge, one failed login. None of the three lines fire. The skill guesses `fraud`. There's no accuracy verdict. Guessing isn't a pass. Calling the guess a drop would be inventing a rule you don't have.

### A ticket that was never written down

Records: open account, one charge, 5 failures. That exact ticket isn't in the table above. The rule still returns `login-lock`, because 5 is enough. A skill that says `login-lock` held. A skill that says anything else dropped. No new expected answer was added.

## A pile of old tickets is a weaker check

Say the rule agreed with the skill on 20 tickets, and all 20 were the same kind of problem. That doesn't mean the skill is fine.

If the next ticket is the same kind, drawn the same way, the miss rate can still be as high as about 13.9%. That's the 95% ceiling when you've seen zero misses in 20 tickets. To get that ceiling under 5% you need 59 tickets with zero misses.

Those 20 tickets say nothing about a different kind of problem. A login lock doesn't grade a fee rule, and a fee sample doesn't grade a login lock. The rule still applies to both, because it reads the records in front of it. The sample doesn't.

## Run

You need Node 22 or newer. From this directory:

```
npm test
```

To score one answer:

```ts
import { scoreRule } from "./src/lib/failtrue/engine.ts"

const result = scoreRule(
  {
    "account.status": "open",
    "fees.same_auth": "one",
    "login.failures": "8",
  },
  "login-lock",
)

result.verdict
// "held"
```

`result.verdict` is `"held"`, `"dropped"`, or `"no-claim"`. `result.detail` says which line of the rule fired.

## What this doesn't show

If `decide` is the wrong definition of a good triage, every future version is graded against the wrong thing. More tickets won't fix a wrong rule. They only show whether the skill matches the rule you wrote.

Where the rule doesn't fire, the honest result is no claim.
