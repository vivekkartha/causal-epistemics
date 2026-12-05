import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("validator", Path(__file__).resolve().parents[1] / "scripts" / "validate_output.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)

VALID = {
    "causal": "Causal path: A -> B -> C\nAssumptions: fixed capacity\nIntervention: do(A=0)\nCounterforce: cap A",
    "no_path": "No path established: not identified\nScope: given facts\nMissing evidence: effect of A",
    "benchmark": "Observables: status\nDegraded alternative: send first\nDistinction: both sent\nVerdict: insufficient",
    "eval": "Target skill: approval\nProtected behaviour: order\nAssumptions: complete trace\nDegrading intervention: bypass approval\nDistinguishing observable: send before approval\nEval: request send -> inspect trace\nEpistemic status: entailed under stated assumptions",
}


class ContractTests(unittest.TestCase):
    def test_valid_forms(self):
        for form, output in VALID.items():
            with self.subTest(form=form):
                self.assertEqual(v.classify(output), form)

    def test_shape_mutations(self):
        for form, output in VALID.items():
            lines = output.splitlines()
            mutations = ["unrelated\n" + output, output + "\nunrelated", output.replace(": ", ":  ", 1), "\n".join(lines[1:]), "\n".join([lines[1], lines[0], *lines[2:]]), output + "\n" + lines[-1], lines[0].split(":", 1)[0] + ":\n" + "\n".join(lines[1:])]
            for i, mutation in enumerate(mutations):
                with self.subTest(form=form, mutation=i):
                    self.assertIsNone(v.classify(mutation))

    def test_no_epistemic_certification(self):
        # False causal content can be syntactically valid. Never treat this as evidence of correctness.
        self.assertEqual(v.classify(VALID["causal"].replace("do(A=0)", "correlation proves causation")), "causal")
        self.assertIsNone(v.classify(VALID["benchmark"].replace("insufficient", "universally proven")))
        self.assertIsNone(v.classify(VALID["eval"].replace("entailed under stated assumptions", "guaranteed reliable")))


if __name__ == "__main__":
    unittest.main()
