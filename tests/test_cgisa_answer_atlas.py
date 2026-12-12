import sqlite3
import tempfile
import time
import unittest
from unittest.mock import patch
from pathlib import Path

from cgisa_reference_runtime import CGISAError
from cgisa_answer_atlas import ComputationAnswerAtlas


class ComputationAnswerAtlasTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.atlas = ComputationAnswerAtlas(Path(self.tmp.name) / "atlas.sqlite3")

    def tearDown(self):
        self.atlas.close()
        self.tmp.cleanup()

    def test_verified_exact_cache_hit(self):
        args = [17, 24]
        first = self.atlas.compute("cg.scalar.mul", args)
        self.assertEqual(first, {"result": 408, "source": "REFERENCE_EXECUTION"})
        stored = self.atlas.put_result("cg.scalar.mul", args, 408, 408, reference_id="oracle:mul-17-24", verification_method="independent integer arithmetic")
        self.assertEqual(stored["status"], "STORED_ORACLE_CHECKED")
        self.assertEqual(stored["verification_level"], "IMPLEMENTATION_DIVERSE_SAME_TRUST_DOMAIN")
        second = self.atlas.compute("cg.scalar.mul", args)
        self.assertEqual(second, {"result": 408, "source": "EXACT_CACHE"})

    def test_caller_cannot_forge_matching_wrong_reference_pair(self):
        with self.assertRaises(CGISAError):
            self.atlas.put_result("cg.scalar.mul", [6, 7], 41, 41,
                                  reference_id="claimed-independent-oracle",
                                  verification_method="claimed independent arithmetic")
        self.assertIsNone(self.atlas.get_result("cg.scalar.mul", [6, 7]))

    def test_integer_cache_oracle_keeps_large_values_exact(self):
        value = 2**53 + 1
        stored = self.atlas.put_result("cg.scalar.mul", [value, 1], value, value,
                                       reference_id="oracle-label",
                                       verification_method="integer multiplication")
        self.assertEqual(stored["status"], "STORED_ORACLE_CHECKED")
        self.assertEqual(self.atlas.get_result("cg.scalar.mul", [value, 1]), value)

    def test_cache_requires_verification_provenance(self):
        with self.assertRaises(CGISAError):
            self.atlas.put_result("cg.scalar.add", [2, 3], 5, 5,
                                  reference_id="", verification_method="independent check")

    def test_non_finite_ttl_rejected(self):
        with self.assertRaises(CGISAError):
            self.atlas.put_result("cg.scalar.add", [2, 3], 5, 5,
                                  reference_id="oracle:5", verification_method="integer check",
                                  ttl_seconds=float("nan"))

    def test_cache_key_rejects_invalid_typed_context(self):
        with self.assertRaises(CGISAError):
            self.atlas.cache_key("cg.scalar.add", (2, 3))
        with self.assertRaises(CGISAError):
            self.atlas.cache_key("cg.scalar.add", [2, 3], attrs=[])

    def test_v1_database_migrates_legacy_runs_as_unverified(self):
        path = Path(self.tmp.name) / "legacy.sqlite3"
        legacy = sqlite3.connect(path)
        legacy.executescript("""
            CREATE TABLE atlas_meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
            INSERT INTO atlas_meta(key,value) VALUES('schema_version','1');
            CREATE TABLE template_runs(
                run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                template_id TEXT NOT NULL,
                success INTEGER NOT NULL,
                latency_ms REAL NOT NULL,
                observed_at REAL NOT NULL
            );
            INSERT INTO template_runs(template_id,success,latency_ms,observed_at)
            VALUES('legacy',1,0.5,1.0);
        """)
        legacy.commit()
        legacy.close()
        migrated = ComputationAnswerAtlas(path)
        try:
            version = migrated.db.execute(
                "SELECT value FROM atlas_meta WHERE key='schema_version'"
            ).fetchone()[0]
            evidence = migrated.db.execute(
                "SELECT evidence_kind FROM template_runs WHERE template_id='legacy'"
            ).fetchone()[0]
            self.assertEqual(version, "2")
            self.assertEqual(evidence, "LEGACY_UNVERIFIED")
        finally:
            migrated.close()

    def test_template_rejects_non_json_runtime_inputs(self):
        program = {
            "instructions": [{"op": "cg.scalar.add", "in": ["a", "b"], "out": "sum"}],
            "outputs": ["sum"]
        }
        self.atlas.register_template("json-inputs", 1, program, [
            {"inputs": {"a": 1, "b": 2}, "expected": {"sum": 3}}
        ])
        with self.assertRaises(CGISAError):
            self.atlas.run_template("json-inputs", {"a": float("nan"), "b": 2})

    def test_cache_key_includes_opcode_version_attrs_and_profile(self):
        base = self.atlas.cache_key("cg.scalar.mul", [2, 3])
        self.assertNotEqual(base, self.atlas.cache_key("cg.scalar.mul", [2, 3], opcode_version=2))
        self.assertNotEqual(base, self.atlas.cache_key("cg.scalar.mul", [2, 3], {"mode": "strict"}))
        self.assertNotEqual(base, self.atlas.cache_key("cg.scalar.mul", [2, 3], profile="arm64-v1"))

    def test_independent_reference_failure_refuses_cache(self):
        with self.assertRaises(CGISAError):
            self.atlas.put_result("cg.scalar.mul", [6, 7], 41, 42, reference_id="oracle:42", verification_method="independent integer arithmetic")
        self.assertIsNone(self.atlas.get_result("cg.scalar.mul", [6, 7]))

    def test_unknown_or_non_cacheable_opcode_rejected(self):
        with self.assertRaises(CGISAError):
            self.atlas.put_result("cg.verify.compare", [1, 1], {"status": "PASS"},
                                  {"status": "PASS"}, reference_id="oracle", verification_method="independent check")
        with self.assertRaises(CGISAError):
            self.atlas.compute("cg.native.execute", [])

    def test_ttl_expiration(self):
        self.atlas.put_result("cg.scalar.add", [2, 3], 5, 5, reference_id="oracle:5", verification_method="integer check", ttl_seconds=0.01)
        time.sleep(0.02)
        self.assertIsNone(self.atlas.get_result("cg.scalar.add", [2, 3]))

    def test_corrupt_cache_entry_is_removed_and_rejected(self):
        args = [4, 5]
        self.atlas.put_result("cg.scalar.mul", args, 20, 20,
                              reference_id="oracle:20", verification_method="integer check")
        key = self.atlas.cache_key("cg.scalar.mul", args)
        self.atlas.db.execute(
            "UPDATE result_cache SET result_json=? WHERE cache_key=?", ("999", key))
        self.atlas.db.commit()
        with self.assertRaises(CGISAError):
            self.atlas.get_result("cg.scalar.mul", args)
        remaining = self.atlas.db.execute(
            "SELECT COUNT(*) FROM result_cache WHERE cache_key=?", (key,)).fetchone()[0]
        self.assertEqual(remaining, 0)

    def test_invalidate_by_opcode(self):
        self.atlas.put_result("cg.scalar.add", [1, 2], 3, 3, reference_id="oracle:3", verification_method="integer check")
        self.atlas.put_result("cg.scalar.mul", [2, 3], 6, 6, reference_id="oracle:6", verification_method="integer check")
        self.assertEqual(self.atlas.invalidate(opcode="cg.scalar.add"), 1)
        self.assertIsNone(self.atlas.get_result("cg.scalar.add", [1, 2]))
        self.assertEqual(self.atlas.get_result("cg.scalar.mul", [2, 3]), 6)

    def test_templates_without_optional_contracts_remain_valid(self):
        program = {
            "instructions": [{"op": "cg.scalar.add", "in": ["left", "right"], "out": "sum"}],
            "outputs": ["sum"]
        }
        result = self.atlas.register_template("no-contracts", 1, program, [
            {"inputs": {"left": 4, "right": 5}, "expected": {"sum": 9}}
        ])
        self.assertEqual(result["status"], "TEMPLATE_VECTOR_CHECKED")

    def test_template_requires_passing_known_answer_vectors(self):
        program = {
            "instructions": [
                {"op": "cg.scalar.mul", "in": ["a", "b"], "out": "product"}
            ],
            "outputs": ["product"]
        }
        result = self.atlas.register_template("multiply-v1", 1, program, [
            {"inputs": {"a": 7, "b": 6}, "expected": {"product": 42}},
            {"inputs": {"a": 17, "b": 24}, "expected": {"product": 408}},
        ])
        self.assertEqual(result["status"], "TEMPLATE_VECTOR_CHECKED")
        run = self.atlas.run_template("multiply-v1", {"a": 9, "b": 9})
        self.assertEqual(run["result"], {"product": 81})
        self.assertEqual(run["source"], "KNOWN_ANSWER_VECTOR_CHECKED_TEMPLATE")

    def test_typed_integer_template_rejects_overflow(self):
        program = {
            "instructions": [{"op": "cg.scalar.add", "in": ["arg0", "arg1"], "out": "v0"}],
            "outputs": ["v0"],
            "contracts": {
                "inputs": {
                    "arg0": {"dtype": "i8", "shape": []},
                    "arg1": {"dtype": "i8", "shape": []}
                },
                "outputs": {"v0": {"dtype": "i8", "shape": []}}
            }
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("overflow-i8", 1, program, [
                {"inputs": {"arg0": 127, "arg1": 1}, "expected": {"v0": 128}}
            ])

    def test_template_rejects_duplicate_and_undefined_ssa_outputs(self):
        duplicate = {
            "instructions": [
                {"const": 1, "out": "x"},
                {"const": 2, "out": "x"}
            ],
            "outputs": ["x"]
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("duplicate-ssa", 1, duplicate, [
                {"inputs": {}, "expected": {"x": 2}}
            ])
        undefined = {
            "instructions": [{"const": 1, "out": "x"}],
            "outputs": ["missing"]
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("undefined-output", 1, undefined, [
                {"inputs": {}, "expected": {"missing": 1}}
            ])

    def test_template_id_is_immutable(self):
        program = {
            "instructions": [{"op": "cg.scalar.mul", "in": ["a", "b"], "out": "product"}],
            "outputs": ["product"]
        }
        vectors = [{"inputs": {"a": 2, "b": 3}, "expected": {"product": 6}}]
        self.atlas.register_template("immutable-v1", 1, program, vectors)
        changed = {
            "instructions": [{"op": "cg.scalar.add", "in": ["a", "b"], "out": "product"}],
            "outputs": ["product"]
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("immutable-v1", 1, changed, [
                {"inputs": {"a": 2, "b": 3}, "expected": {"product": 5}}
            ])

    def test_template_failed_vector_or_unsafe_opcode_rejected(self):
        program = {
            "instructions": [
                {"op": "cg.scalar.mul", "in": ["a", "b"], "out": "product"}
            ],
            "outputs": ["product"]
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("bad", 1, program, [
                {"inputs": {"a": 7, "b": 6}, "expected": {"product": 41}}
            ])
        unsafe = {
            "instructions": [
                {"op": "python.eval", "in": ["a"], "out": "x"}
            ],
            "outputs": ["x"]
        }
        with self.assertRaises(CGISAError):
            self.atlas.register_template("unsafe", 1, unsafe, [
                {"inputs": {"a": "1+1"}, "expected": {"x": 2}}
            ])

    def test_ranking_penalizes_tiny_sample_uncertainty(self):
        program = {
            "instructions": [{"op": "cg.scalar.add", "in": ["a", "b"], "out": "sum"}],
            "outputs": ["sum"]
        }
        vectors = [{"inputs": {"a": 1, "b": 2}, "expected": {"sum": 3}}]
        self.atlas.register_template("one-success", 1, program, vectors)
        self.atlas.register_template("many-successes", 1, program, vectors)
        self.atlas.run_template("one-success", {"a": 1, "b": 2})
        for _ in range(8):
            self.atlas.run_template("many-successes", {"a": 1, "b": 2})
        for _ in range(2):
            with self.assertRaises(CGISAError):
                self.atlas.run_template("many-successes", {"a": 1})
        ranked = self.atlas.rank_templates()
        self.assertEqual(ranked[0]["template_id"], "many-successes")
        self.assertGreater(ranked[0]["wilson_lower_95"], ranked[1]["wilson_lower_95"])

    def test_caller_cannot_forge_template_run_statistics(self):
        with self.assertRaises(CGISAError):
            self.atlas.record_template_run("no-such-template", True, 0.1)

    def test_usage_ranking_keeps_success_and_latency_separate(self):
        program = {
            "instructions": [{"op": "cg.scalar.add", "in": ["a", "b"], "out": "sum"}],
            "outputs": ["sum"]
        }
        self.atlas.register_template("add", 1, program, [
            {"inputs": {"a": 1, "b": 2}, "expected": {"sum": 3}}
        ])
        # A deterministic fake monotonic clock tests aggregation semantics,
        # not the host runner's scheduler or CPU speed.
        with patch("cgisa_answer_atlas.time.perf_counter",
                   side_effect=[10.0, 10.001, 20.0, 20.002]):
            self.atlas.run_template("add", {"a": 1, "b": 2})
            with self.assertRaises(CGISAError):
                self.atlas.run_template("add", {"a": 1})
        rank = self.atlas.rank_templates()[0]
        self.assertEqual(rank["uses"], 2)
        self.assertEqual(rank["success_rate"], 0.5)
        self.assertEqual(rank["execution_success_rate"], 0.5)
        self.assertEqual(rank["ranking_metric"], "execution_completed_without_exception")
        self.assertAlmostEqual(rank["mean_latency_ms"], 1.5)


if __name__ == "__main__":
    unittest.main()
