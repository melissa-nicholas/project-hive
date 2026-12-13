import unittest
from evals.evaluate import evaluate

class EvaluationTests(unittest.TestCase):
    def test_empty_trace_does_not_pass(self):
        case = {"id":"test", "max_calls":12, "test_id":"test.x", "failing_groups":1, "model":"x"}
        result = evaluate({"status":"report_generated","report":"","trace":[]}, case)
        self.assertFalse(result["checks"]["report_generated"])
        self.assertFalse(result["checks"]["within_tool_budget"])
        self.assertFalse(result["checks"]["expected_failure_observed"])

    def test_matching_evidence(self):
        case = {"id":"test", "max_calls":12, "test_id":"test.x", "failing_groups":1, "model":"x"}
        run = {"status":"report_generated","report":"report","trace":[
            {"tool":"failures","result":[{"unique_id":"test.x","failures":1}]},
            {"tool":"model","result":{"name":"x"}}]}
        result = evaluate(run, case)
        self.assertTrue(all(result["checks"].values()))
        self.assertTrue(all(c["score"] is None for c in result["reasoning_rubric"]))
        run["trace"].append({"tool":"query","result":{"error":"failed"}})
        self.assertFalse(evaluate(run, case)["checks"]["no_tool_errors"])
