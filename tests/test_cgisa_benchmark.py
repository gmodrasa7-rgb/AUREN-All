import unittest

from cgisa_reference_runtime import CGISAError
from cgisa_benchmark import run_benchmark, _percentile


class CGISABenchmarkTests(unittest.TestCase):
    def test_correctness_gated_interleaved_benchmark(self):
        result = run_benchmark(
            {"baseline": lambda: 6 * 7, "candidate": lambda: 42},
            42, warmups=2, iterations=10, target_profile="test-cpu"
        )
        self.assertEqual(result["measurement"], "steady_state_host_call_latency")
        self.assertEqual(result["results"]["baseline"]["correctness"], "PASS")
        self.assertEqual(result["results"]["candidate"]["samples"], 10)
        self.assertEqual(
            result["results"]["baseline"]["output_sha256"],
            result["results"]["candidate"]["output_sha256"]
        )

    def test_incorrect_case_fails_closed(self):
        with self.assertRaises(CGISAError):
            run_benchmark({"wrong": lambda: 41}, 42, warmups=0, iterations=10)

    def test_invalid_iteration_count_rejected(self):
        with self.assertRaises(CGISAError):
            run_benchmark({"ok": lambda: 1}, 1, warmups=0, iterations=1)

    def test_percentile_bounds(self):
        self.assertEqual(_percentile([1.0, 2.0, 3.0, 4.0], 0), 1.0)
        self.assertEqual(_percentile([1.0, 2.0, 3.0, 4.0], 100), 4.0)
        with self.assertRaises(CGISAError):
            _percentile([1.0], 101)


if __name__ == "__main__":
    unittest.main()
