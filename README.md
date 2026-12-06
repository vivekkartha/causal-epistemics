# Failtrue

A test of `triage-member-issue` covers every input only when correctness is a rule you can run on the records. A saved answer from one ticket does not.

## The rule

1. If account status is closed, the category is `closed-account`.
2. Otherwise, if the same auth was charged twice, the category is `duplicate-fee`.
3. Otherwise, if login failures are 5 or more, the category is `login-lock`.
4. If none of those fire, there is no accuracy verdict.

Accuracy dropped when the skill's category disagrees with that function. A different problem is handled by the same function. It is not a miss.

## What a saved test does instead

A test written on one duplicate-fee ticket says "pass" only when the answer is `duplicate-fee`.

- A correct login lock fails that test. That is a false drop.
- A login lock labeled `duplicate-fee` passes that test. That is a false pass.
- Agreeing on the original ticket does not make the saved answer a test of the skill.

## A labeled sample is weaker than the rule

Zero misses on 20 tickets from one stream means the miss rate on a new ticket from that same stream is under about 13.9%, at 95% confidence. A ceiling under 5% needs 59 clean tickets. The bound does not apply to a different kind of problem. The rule does.

## Run

Node 22 or newer:

```
npm test
```

`decide` in `src/lib/failtrue/engine.ts` is the stand-in rule. Replace that function with the real decision function for a skill. Do not add expected answers.

## What this does not show

If the rule is the wrong definition of a good triage, the test enforces the wrong definition on every input. Cases cannot repair a wrong rule. Where the rule does not fire, there is no verdict.
