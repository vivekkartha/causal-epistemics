# Causal epistemics

This checks whether a skill is still right when the problem changes.

A saved answer from one ticket cannot do that. If the test only accepts `duplicate-fee`, then a correct answer to a login problem looks like a failure. The skill did not get worse. The test never knew about any other problem.

A check that covers every input is a rule you can run on the records. The skill dropped in accuracy when its category and that rule disagree. A problem you never wrote down is still decided, as long as the records make a rule fire. If no rule fires, there is no verdict. That is not a pass, and it is not a drop.

The rule below is a stand-in for a skill called `triage-member-issue`. It is not your work skill. Replace `decide` in [src/lib/failtrue/engine.ts](src/lib/failtrue/engine.ts) with the real decision function. Do not add a list of expected answers.

## The rule

Look at the records in this order. First match wins.

```mermaid
flowchart TD
  start[Records the skill retrieved] --> closed{Account closed?}
  closed -->|yes| ca[closed-account]
  closed -->|no| fee{Same auth charged twice?}
  fee -->|yes| df[duplicate-fee]
  fee -->|no| login{Login failures 5 or more?}
  login -->|yes| ll[login-lock]
  login -->|no| none[No rule fires. No verdict.]
```

Closed wins even when the same records also show a double charge and a login lock. That order is part of the rule. Change the order and you have changed what "accurate" means.

## How a ticket is scored

```mermaid
flowchart TD
  said[Category the skill named] --> same{Same as the rule?}
  rule[Category the rule returns] --> same
  same -->|yes| held[Accuracy held]
  same -->|no| dropped[Accuracy dropped]
  rule -.->|nothing fires| claim[No claim. Do not score this ticket.]
```

## Five tickets

The saved test on the right was written from one duplicate-fee ticket. It passes only when the skill says `duplicate-fee`.

| What happened | Records | Skill says | Rule | Saved test |
| --- | --- | --- | --- | --- |
| Charged twice, skill is right | open, two charges, 0 failures | duplicate-fee | Accuracy held | Agrees, only because this is the ticket it was written from |
| Cannot sign in, skill is right | open, one charge, 8 failures | login-lock | Accuracy held | False drop. The answer is not duplicate-fee |
| Cannot sign in, skill repeats the old answer | open, one charge, 8 failures | duplicate-fee | Accuracy dropped | False pass. The answer is the saved one, and it is wrong |
| Account is closed, and the other two also look true | closed, two charges, 8 failures | closed-account | Accuracy held | False drop |
| Nothing in the records decides | open, one charge, 1 failure | fraud | No claim | Does not count |

### A correct login lock is not a drop

Records:

- account status: open
- same auth charged: once
- login failures: 8

The rule skips "closed", skips "charged twice", and stops on 8 failures. It returns `login-lock`. The skill said `login-lock`. Accuracy held.

The saved test fails, because the answer is not `duplicate-fee`. That failure is the test being wrong.

### The same login, with the old answer pasted on

Same records. The skill says `duplicate-fee`.

The rule still returns `login-lock`. Accuracy dropped.

The saved test passes, because it was only looking for `duplicate-fee`. It missed the error. It would also have failed the correct answer above, so when it fails you still do not know whether the skill is wrong.

### Closed comes first

Records say the account is closed, the same auth was charged twice, and there were 8 login failures. All three lines of the rule could fire. The first one wins, so the category is `closed-account`. A skill that says `duplicate-fee` here has dropped, even though a double charge is sitting in the records.

### Nothing to score

Records say the account is open, one charge, one failed login. None of the three lines fire. The skill guesses `fraud`. There is no accuracy verdict. Guessing is not a pass. Calling the guess a drop would be inventing a rule you do not have.

### A ticket that was never written down

Records: open account, one charge, 5 failures. That exact ticket is not in the table above. The rule still returns `login-lock`, because 5 is enough. A skill that says `login-lock` held. A skill that says anything else dropped. No new expected answer was added.

## A pile of old tickets is a weaker check

Suppose the rule agreed with the skill on 20 tickets, and all 20 were the same kind of problem. That does not mean the skill is fine.

If the next ticket is the same kind, drawn the same way, the miss rate can still be as high as about 13.9%. That is the 95% ceiling when you have seen zero misses in 20 tickets. To get that ceiling under 5% you need 59 tickets with zero misses.

Those 20 tickets say nothing about a different kind of problem. A login lock does not grade a fee rule, and a fee sample does not grade a login lock. The rule still applies to both, because it reads the records in front of it. The sample does not.

## Run

Node 22 or newer, from this directory:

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

## What this does not show

If `decide` is the wrong definition of a good triage, every future version is graded against the wrong thing. More tickets will not fix a wrong rule. They only show whether the skill matches the rule you wrote.

Where the rule does not fire, the honest result is no claim.
