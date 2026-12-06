---
name: causal-epistemics
description: >
  Check whether a skill or agent is still right when the problem changes.
  Use when writing or editing a SKILL.md, when a model or a rule changes, or
  when someone wants a test that detects an accuracy drop on every input.
  Do not score a skill by whether it repeats a saved answer from one example.
---

# Causal epistemics

A saved answer can't tell you if a skill is still right when the problem changes. Write a rule you can run on the records. Score the skill against that rule.

If you can't write the rule, say so. A list of expected answers is not a substitute.

## Don't do this

Don't store the right category next to one ticket and compare strings.

That test only accepts `duplicate-fee`. The skill correctly says `login-lock` on a login problem. The test calls it a failure. The skill didn't get worse. The test never knew about any other problem.

Same records, and the skill wrongly says `duplicate-fee`. The saved test passes. It missed the error.

## What to do

1. Name the skill's job in one line. Example: given the records, pick one category.
2. Write the rule as a function of those records. First match wins. The order is part of the rule. Change the order and you've changed what "accurate" means.
3. Each line returns a category, or the rule returns nothing.
4. Score one run:
   - same category as the rule: accuracy held
   - a different category: accuracy dropped
   - the rule returns nothing: no claim. That's not a pass, and it's not a drop
5. A problem you never wrote down is still decided, as long as a rule fires. Don't add an expected answer for it.

The rule has to be the definition of a right answer. If the rule is wrong, every future version is graded against the wrong thing. More tickets won't fix a wrong rule.

## What a pile of tickets can say

If the rule agreed with the skill on 20 tickets, and all 20 were the same kind of problem, the skill isn't shown to be fine.

Zero misses in n tickets, same kind, drawn the same way: the 95% ceiling on the miss rate is `1 - 0.05^(1/n)`.

- 20 tickets, zero misses: about 13.9%
- under 5%: 59 tickets with zero misses

Those tickets say nothing about a different kind of problem. A login sample doesn't grade a fee rule. The rule still applies to both, because it reads the records in front of it. The sample doesn't.

## How to report

Lead with the verdict. Then the records, the category the skill gave, and the category the rule returned. If the rule returned nothing, say there's no claim and stop.

If you're reporting a sample, give n, the number of misses, the ceiling, and this sentence: this says nothing about a different kind of problem.

If you have no rule, say: I can't tell whether accuracy dropped on inputs a rule doesn't cover.

## Worked example

This folder's rule is a stand-in for a skill called `triage-member-issue`. It isn't the user's work skill. Don't apply it to a different skill.

First match wins:

- account closed → `closed-account`
- same auth charged twice → `duplicate-fee`
- login failures are 5 or more → `login-lock`
- otherwise no claim

Closed wins even when the same records also show a double charge and a login lock.

Run the checks from this folder:

```
npm test
```

You need Node 22 or newer. To score one answer, use `scoreRule` in `src/lib/failtrue/engine.ts`. `result.verdict` is `"held"`, `"dropped"`, or `"no-claim"`.
