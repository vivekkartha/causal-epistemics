import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_confirmation as c


MODEL = "example-model-2026-01-01"
ARMS = {"baseline": "", "original": "original bundle", "revised": "revised bundle"}
CASES = [{"id": "private-fixture", "prompt": "New task with a known causal contrast."}]


def stored_receipt(index, **changes):
    return {"request_id": f"req_{index}", "response": {
        "id": f"resp_{index}", "model": MODEL, "status": "completed", "service_tier": "default",
        "previous_response_id": None, "conversation": None, "output": [
            {"type": "message", "role": "assistant", "content": [{"type": "output_text", "text": "Reasoned answer."}]}
        ], **changes
    }}


class ConfirmationIntegrity(unittest.TestCase):
    def run_collection(self, fn, directory):
        return c.collect(CASES, ARMS, directory, MODEL, 100, 1, 42, {}, fn)

    def test_complete_stateless_collection_releases_only_blind_rows(self):
        with tempfile.TemporaryDirectory() as temp:
            dest, sent = Path(temp) / "out", []
            def invoke(payload):
                sent.append(payload)
                return stored_receipt(len(sent))
            self.run_collection(invoke, dest)
            self.assertEqual(len(sent), 3)
            self.assertEqual({x["instructions"] for x in sent},
                             {c.WRAPPER, c.WRAPPER + "\n\noriginal bundle", c.WRAPPER + "\n\nrevised bundle"})
            for request in sent:
                self.assertEqual(request["model"], MODEL)
                self.assertEqual(request["tools"], [])
                self.assertNotIn("conversation", request)
                self.assertNotIn("previous_response_id", request)
                self.assertFalse(request["store"])
                self.assertEqual(request["input"], [{"role": "user", "content": CASES[0]["prompt"]}])
            blind = json.loads((dest / "blind.json").read_text())
            self.assertTrue(all(set(row) == {"id", "case", "prompt", "response"} for row in blind))
            self.assertEqual(len(list((dest / "restricted").glob("*.receipt.json"))), 3)

    def test_integrity_faults_stop_at_first_answer_and_withhold_grading(self):
        faults = [
            {"model": "different-snapshot"},
            {"status": "incomplete"},
            {"previous_response_id": "resp_previous"},
            {"conversation": {"id": "conv_previous"}},
            {"output": []},
            {"output": [{"type": "message", "role": "assistant", "content": [{"type": "refusal"}]}]},
            {"output": [{"type": "function_call"}]},
            {"service_tier": "flex"},
        ]
        for fault in faults:
            with self.subTest(fault=fault), tempfile.TemporaryDirectory() as temp:
                dest, sent = Path(temp) / "out", []
                def invoke(payload):
                    sent.append(payload)
                    return stored_receipt(1, **fault)
                with self.assertRaises(c.InvalidRun):
                    self.run_collection(invoke, dest)
                self.assertEqual(len(sent), 1)
                self.assertFalse((dest / "blind.json").exists())
                self.assertEqual(json.loads((dest / "restricted/manifest.json").read_text())["status"], "invalid")
                self.assertEqual(len(list((dest / "restricted").glob("*.receipt.json"))), 1)

    def test_duplicate_response_or_http_request_forbids_packet(self):
        for receipt in ({"id": "resp_1"}, {}):
            with self.subTest(receipt=receipt), tempfile.TemporaryDirectory() as temp:
                dest, sent = Path(temp) / "out", []
                def invoke(payload):
                    sent.append(payload)
                    current = stored_receipt(len(sent), **(receipt if len(sent) > 1 else {}))
                    if not receipt:
                        current["request_id"] = "req_1"
                    return current
                with self.assertRaises(c.InvalidRun):
                    self.run_collection(invoke, dest)
                self.assertEqual(len(sent), 2)
                self.assertFalse((dest / "blind.json").exists())

    def test_holdout_requires_precommitted_bytes_and_no_public_prompt_or_rubric(self):
        with tempfile.TemporaryDirectory() as temp:
            public, private = Path(temp) / "public", Path(temp) / "private"
            public.write_text(json.dumps({"test_cases": [{"prompt": "Known public prompt"}]}))
            def load(case, correct_digest=True):
                private.write_text(json.dumps({"test_cases": [case]}))
                return c.read_cases(private, c.digest(private.read_bytes()) if correct_digest else "bad", public)
            self.assertEqual(load(CASES[0]), CASES)
            for case, good_hash in [(CASES[0], False), (dict(CASES[0], prompt="KNOWN  public prompt"), True),
                                    (dict(CASES[0], expect=["leak"]), True)]:
                with self.assertRaises(c.InvalidRun):
                    load(case, good_hash)


if __name__ == "__main__":
    unittest.main()
