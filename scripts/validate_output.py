#!/usr/bin/env python3
"""Reject any output that does not match the rigid causal-epistemics forms."""
import sys
import re

VALID_PATTERNS = [
    r"^DAG:\n- Action licensed by principle: .+\n- Change produced: .+\n- Feedback into future application: .+\n\nIntervention that isolates the destroyer:\ndo\(.+\) vs do\(not .+\) changes .+\n\nCounterforce that interrupts harmful path while preserving benefit:\n.+$",
    r"^No causal path identified\.\nVariables examined: .+\nNo intervention found that alters conditions or effectiveness of the principle\.$",
    r"^Observables: .+\nSmallest intervention that makes degraded behaviour match healthy observables: .+\nIf none: current evidence isolates the protected effect\.\nIf exists: observables insufficient\.$",
    r"^Target skill: .+\nProtected behaviour: .+\nAnalysis: .+\nDegrading intervention: do\(.+\)\nDistinguishing observable: .+\nEval: .+ → expect .+\nEpistemic status: If this eval must be executed to confirm reliability, the analysis is incomplete\.$",
]

def main():
    text = sys.stdin.read().strip()
    for pat in VALID_PATTERNS:
        if re.match(pat, text, re.DOTALL | re.MULTILINE):
            print("valid")
            return 0
    print("invalid", file=sys.stderr)
    return 1

if __name__ == "__main__":
    sys.exit(main())