# Causal epistemics

Causal epistemics is a prompt you install as a skill in an AI assistant such as Claude Code or Codex. It helps you decide what answers to expect when you write regression tests for another skill.

Use it when you're changing a skill and want to make sure it still handles the same cases correctly. Give it the instructions for the behavior you want to keep. It pulls out the rules you can use to set expected answers in your own eval suite. If you include a test input and the skill's actual answer, it can check whether the rules support that answer.

## Example

Suppose your skill sorts support tickets. Closed accounts come first, then duplicate charges, then login problems with at least five failed attempts. The first matching rule wins.

A check that always expects `duplicate-fee` would reject a correct `login-lock` answer and accept the wrong answer if the skill repeats `duplicate-fee`. Instead, give each test an expectation that follows from its input.

| Ticket | Expected answer |
| --- | --- |
| Open account, duplicate charge, no failed logins | `duplicate-fee` |
| Open account, no duplicate charge, five failed logins | `login-lock` |
| Closed account, duplicate charge, five failed logins | `closed-account` |
| Open account, no duplicate charge, four failed logins | The rules don't say what to return |

The last case exposes a gap in the instructions. Define the intended fallback before adding an assertion for it.

## Install and use

Clone the repo into your assistant's skills directory. Keep the folder named `causal-epistemics` so it contains `causal-epistemics/SKILL.md`.

| Assistant | Where to clone |
| --- | --- |
| Claude Code | `~/.claude/skills/causal-epistemics` for all projects or `.claude/skills/causal-epistemics` for one project |
| Codex, Cursor, Gemini CLI | `~/.agents/skills/causal-epistemics` |

Start a new session and ask your assistant to review a skill.

> Use causal-epistemics to review path/to/SKILL.md. What should my eval check?

You can also paste the skill's instructions directly. Review the checklist before using it to set expectations in your eval suite.

## Run the demo tests

Run `npm test` with Node.js 22.6 or later. The TypeScript demo tests the support-ticket rules above. Running your own skill and checking future versions happens in your eval suite.
