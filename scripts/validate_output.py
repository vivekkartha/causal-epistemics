#!/usr/bin/env python3
"""Validate envelope only; never certify a causal claim."""
import re
import sys

FORMS = {
    "causal": ("Causal path:", "Assumptions:", "Intervention:", "Counterforce:"),
    "no_path": ("No path established:", "Scope:", "Missing evidence:"),
    "benchmark": ("Observables:", "Degraded alternative:", "Distinction:", "Verdict:"),
    "eval": ("Target skill:", "Protected behaviour:", "Assumptions:", "Degrading intervention:", "Distinguishing observable:", "Eval:", "Epistemic status:"),
}
VERDICTS = {"insufficient", "distinguishes specified alternatives", "indeterminate"}
STATUSES = {"entailed under stated assumptions", "empirical validation pending"}


def classify(text):
    lines = text.strip("\n").splitlines()
    for name, labels in FORMS.items():
        if len(lines) != len(labels):
            continue
        if not all(re.fullmatch(re.escape(label) + r" \S(?:.*\S)?", line) for label, line in zip(labels, lines)):
            continue
        if name == "benchmark" and lines[-1].split(": ", 1)[1] not in VERDICTS:
            continue
        if name == "eval" and lines[-1].split(": ", 1)[1] not in STATUSES:
            continue
        return name
    return None


def main():
    valid = classify(sys.stdin.read()) is not None
    print("valid" if valid else "invalid", file=sys.stdout if valid else sys.stderr)
    return 0 if valid else 1


if __name__ == "__main__":
    sys.exit(main())
