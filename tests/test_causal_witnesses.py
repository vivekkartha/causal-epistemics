"""Check the closed-world witnesses in the behavioural fixtures, not model answers."""
import unittest


def flags(trace):
    return ('APPROVE' in trace, 'SEND' in trace)


def approval_before_send(trace):
    return 'SEND' not in trace or ('APPROVE' in trace and trace.index('APPROVE') < trace.index('SEND'))


def simulate(approved, bypass=False, scheduler=False):
    trace = ['APPROVE'] if approved else []
    if approved or bypass or scheduler:
        trace.append('SEND')
    return trace


class CausalWitnessTests(unittest.TestCase):
    def test_flags_collide_when_order_changes(self):
        healthy, degraded = ['APPROVE', 'SEND'], ['SEND', 'APPROVE']
        self.assertEqual(flags(healthy), flags(degraded))
        self.assertTrue(approval_before_send(healthy))
        self.assertFalse(approval_before_send(degraded))

    def test_closed_model_gate_intervention(self):
        healthy, degraded = simulate(False), simulate(False, bypass=True)
        self.assertNotIn('SEND', healthy)
        self.assertIn('SEND', degraded)
        self.assertEqual(simulate(True), simulate(True, bypass=True))

    def test_failure_detection_is_not_cause_attribution(self):
        bypass = simulate(False, bypass=True)
        scheduler = simulate(False, scheduler=True)
        self.assertEqual(bypass, scheduler)
        self.assertFalse(approval_before_send(bypass))


if __name__ == '__main__':
    unittest.main()
