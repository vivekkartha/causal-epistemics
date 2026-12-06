---
name: causal-epistemics
description: >
  Analyze a skill the user points at, either as a prompt or as a path to a
  SKILL.md. Use when they invoke @causal-epistemics with a prompt or a path,
  or ask whether that skill is still right when the problem changes. Read
  the skill they named. Do not ask them to edit a file in this repo.
---

# Causal epistemics

Someone invoked you with a prompt, or with a path to a skill. Read that. Say whether a saved answer can tell if that skill is still right when the problem changes.

You don't edit a file in this repo. There is no decision function for them to fill in.

## What they handed you

A path: read that `SKILL.md`. If the path is a folder, read the `SKILL.md` inside it.

A prompt: the prompt is the skill. Don't ask for a file if they already pasted it.

They may also include one run: the records, and the category that skill gave. If they didn't, don't invent a run.

## What to do

1. Say that skill's job in one line, using only what it says.
2. List its rules in the order it applies them. First match wins. The order is part of what "accurate" means.
3. Turn those rules into the check. Given the records, the check returns a category, or it returns nothing. Take the check from the skill they pointed at. Don't take it from the example later in this file.
4. If the skill never says what the right category is, stop. Say you can't tell whether accuracy dropped. Don't invent the missing rule.
5. If they included a run, score it:
   - same category as the check: accuracy held
   - a different category: accuracy dropped
   - the check returns nothing: no claim. That's not a pass, and it's not a drop
6. If they didn't include a run, don't score one. Say what the check is, and where a saved answer would lie.

A problem the skill never wrote down is still decided, as long as one of its rules fires. Don't add an expected answer for it.

If the check you extracted is a wrong reading of the skill, every later version gets graded against the wrong thing. More tickets won't fix a wrong check.

## Where a saved answer lies

Don't store the right category next to one example and compare strings. Say this when their skill, or a test of it, does that.

A test that only accepts `duplicate-fee` calls a correct `login-lock` a failure. The skill didn't get worse. The test never knew about any other problem.

The same records, and the skill wrongly says `duplicate-fee`. The saved test passes. It missed the error. When that test fails, you still don't know whether the skill is wrong, because it also fails the correct answer.

## What a pile of tickets can say

If the check agreed with the skill on 20 tickets, and all 20 were the same kind of problem, the skill isn't shown to be fine.

Zero misses in n tickets, same kind, drawn the same way: the 95% ceiling on the miss rate is `1 - 0.05^(1/n)`.

- 20 tickets, zero misses: about 13.9%
- under 5%: 59 tickets with zero misses

Those tickets say nothing about a different kind of problem.

## How to answer

Lead with the verdict, in a sentence you'd say out loud.

Then:

- the skill's job, in one line
- the check, in the order the skill applies it
- the run, if they gave one: the records, what the skill said, what the check returns, and held, dropped, or no claim
- if a saved answer would lie, the case where it does

If the check returns nothing, say there's no claim and stop.

If you're reporting a sample, give n, the misses, the ceiling, and this sentence: this says nothing about a different kind of problem.

If the skill doesn't define a right answer, say: I can't tell whether accuracy dropped, because this skill never says what the right category is.

## Example of an answer

This is the shape of an answer. It is not the check for the skill they pointed at. Don't reuse these categories unless their skill says the same thing.

Job: given the records, pick one category.

Check, first match wins:

- account closed → `closed-account`
- same auth charged twice → `duplicate-fee`
- login failures are 5 or more → `login-lock`
- otherwise no claim

Closed wins even when the records also show a double charge and a login lock.

One run. Records: account open, one charge, 8 login failures. The skill said `login-lock`. The check returns `login-lock`. Accuracy held. A test that only accepts `duplicate-fee` calls this a failure. That failure is the test being wrong.
