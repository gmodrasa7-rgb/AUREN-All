import unittest

from cgisa_reference_runtime import CGISAError
from cgisa_answer_atlas import ComputationAnswerAtlas
from cgisa_trace_atlas import ComputationTraceAtlas, normalize_trace


def make_trace(trace_id, source_id, prefix="x"):
    return {
        "schema_version": 1,
        "trace_id": trace_id,
        "source_id": source_id,
        "operations": [
            {
                "op": "cg.scalar.mul", "version": 1,
                "inputs": [
                    {"ref": "arg0", "dtype": "i32", "shape": []},
                    {"ref": "arg1", "dtype": "i32", "shape": []}
                ],
                "outputs": [{"ref": prefix + "product", "dtype": "i32", "shape": []}],
                "attrs": {}
            },
            {
                "op": "cg.scalar.add", "version": 1,
                "inputs": [
                    {"ref": prefix + "product", "dtype": "i32", "shape": []},
                    {"ref": "arg2", "dtype": "i32", "shape": []}
                ],
                "outputs": [{"ref": prefix + "sum", "dtype": "i32", "shape": []}],
                "attrs": {}
            }
        ]
    }


class ComputationTraceAtlasTests(unittest.TestCase):
    def setUp(self):
        self.atlas = ComputationTraceAtlas()

    def tearDown(self):
        self.atlas.close()

    def test_opaque_uuid_tokens_may_start_with_digits(self):
        trace = make_trace("12345678-1234-1234-1234-123456789abc",
                           "98765432-1234-1234-1234-123456789abc")
        self.assertEqual(normalize_trace(trace)["schema_version"], 1)

    def test_ssa_names_do_not_change_normalized_fingerprint(self):
        a = normalize_trace(make_trace("trace-id-00000001", "source-id-00000001", "left"))
        b = normalize_trace(make_trace("trace-id-00000002", "source-id-00000002", "right"))
        self.assertEqual(a, b)

    def test_integer_commutative_ops_normalize_operand_order(self):
        left = make_trace("trace-id-00000001", "source-id-00000001", "left")
        right = make_trace("trace-id-00000002", "source-id-00000002", "right")
        right["operations"][0]["inputs"].reverse()
        self.assertEqual(normalize_trace(left), normalize_trace(right))

    def test_floating_point_operand_order_is_preserved(self):
        left = make_trace("trace-id-00000001", "source-id-00000001", "left")
        right = make_trace("trace-id-00000002", "source-id-00000002", "right")
        for trace in (left, right):
            trace["operations"][0]["inputs"][0]["dtype"] = "f32"
            trace["operations"][0]["inputs"][1]["dtype"] = "f32"
        right["operations"][0]["inputs"].reverse()
        self.assertNotEqual(normalize_trace(left), normalize_trace(right))

    def test_trace_values_and_unknown_fields_are_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["values"] = [10, 20]
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_prompt_or_raw_output_fields_are_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["prompt"] = "private content"
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_unknown_attributes_are_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["attrs"]["user_text"] = "secret"
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_ingest_and_operation_frequency(self):
        self.atlas.ingest(make_trace("trace-id-00000001", "source-id-00000001"))
        self.atlas.ingest(make_trace("trace-id-00000002", "source-id-00000002", "other"))
        top = self.atlas.top_operations()
        self.assertEqual(top[0]["independent_sources"], 2)
        self.assertEqual(top[0]["occurrences"], 2)

    def test_duplicate_trace_is_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        self.atlas.ingest(trace)
        with self.assertRaises(CGISAError):
            self.atlas.ingest(trace)

    def test_ngram_requires_independent_sources(self):
        self.atlas.ingest(make_trace("trace-id-00000001", "source-id-00000001"))
        self.assertEqual(self.atlas.mine_ngrams(min_sources=2), [])
        self.atlas.ingest(make_trace("trace-id-00000002", "source-id-00000002", "other"))
        patterns = self.atlas.mine_ngrams(min_sources=2, max_n=2)
        self.assertTrue(patterns)
        self.assertTrue(all(item["independent_sources"] == 2 for item in patterns))
        self.assertTrue(all(item["status"] == "candidate" for item in patterns))

    def test_candidate_becomes_typed_template_only_after_known_answers(self):
        self.atlas.ingest(make_trace("trace-id-00000001", "source-id-00000001"))
        self.atlas.ingest(make_trace("trace-id-00000002", "source-id-00000002", "other"))
        patterns = self.atlas.mine_ngrams(min_sources=2, max_n=2)
        proposal = self.atlas.candidate_program(patterns[0]["pattern_fingerprint"])
        self.assertEqual(proposal["status"], "PROPOSED_TEMPLATE_NOT_VERIFIED")
        program = proposal["program"]
        runtime = ComputationAnswerAtlas()
        try:
            promoted = runtime.register_template("trace-template-v1", 1, program, [
                {"inputs": {"arg0": 2, "arg1": 3, "arg2": 4}, "expected": {"v1": 10}}
            ])
            self.assertEqual(promoted["status"], "TEMPLATE_VECTOR_CHECKED")
            result = runtime.run_template("trace-template-v1", {
                "arg0": 5, "arg1": 6, "arg2": 7
            })
            self.assertEqual(result["result"], {"v1": 37})
        finally:
            runtime.close()

    def test_multiple_traces_from_one_source_are_not_independent(self):
        self.atlas.ingest(make_trace("trace-id-00000001", "source-id-00000001"))
        self.atlas.ingest(make_trace("trace-id-00000002", "source-id-00000001", "other"))
        self.assertEqual(self.atlas.mine_ngrams(min_sources=2), [])

    def test_forward_ssa_reference_is_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["inputs"][0]["ref"] = "later_output"
        trace["operations"][1]["outputs"][0]["ref"] = "later_output"
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_free_form_attribute_string_is_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["attrs"]["layout"] = "private user content"
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_non_finite_attribute_is_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["attrs"]["epsilon"] = float("inf")
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_negative_dimension_below_dynamic_sentinel_rejected(self):
        trace = make_trace("trace-id-00000001", "source-id-00000001")
        trace["operations"][0]["inputs"][0]["shape"] = [-2]
        with self.assertRaises(CGISAError):
            normalize_trace(trace)

    def test_unbounded_or_invalid_limits_rejected(self):
        with self.assertRaises(CGISAError):
            self.atlas.top_operations(limit=True)
        with self.assertRaises(CGISAError):
            self.atlas.mine_ngrams(min_sources=1)


if __name__ == "__main__":
    unittest.main()
