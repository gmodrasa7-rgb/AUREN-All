import json
import pathlib
import unittest

from cgisa_reference_runtime import CGISAError, execute_instruction, execute_program, verify_compare


ROOT = pathlib.Path(__file__).resolve().parents[1]


class CGISAReferenceRuntimeTests(unittest.TestCase):
    def test_registry_json_and_unique_ids(self):
        registry = json.loads((ROOT / "specs/cgisa-registry-v1.json").read_text())
        ids = [op["id"] for op in registry["operations"]]
        self.assertEqual(len(ids), len(set(ids)))
        required = {"id", "version", "class", "mnemonic", "semantics",
                    "operands", "effects", "numeric_contract", "verification"}
        for op in registry["operations"]:
            self.assertTrue(required <= set(op))
            self.assertEqual(op["status"], "proposed")

    def test_schema_is_valid_json_schema_document(self):
        schema = json.loads((ROOT / "specs/cgisa-op-v1.schema.json").read_text())
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["type"], "object")
        self.assertTrue(set(schema["required"]) <= set(schema["properties"]))

    def test_scalar_arithmetic(self):
        self.assertEqual(execute_instruction("cg.scalar.add", [4, 5]), 9)
        self.assertEqual(execute_instruction("cg.scalar.sub", [9, 5]), 4)
        self.assertEqual(execute_instruction("cg.scalar.mul", [6, 7]), 42)
        self.assertEqual(execute_instruction("cg.scalar.div", [9, 3]), 3)

    def test_reject_empty_non_object_attributes(self):
        with self.assertRaises(CGISAError):
            execute_instruction("cg.scalar.add", [1, 2], [])

    def test_reject_division_by_zero(self):
        with self.assertRaises(CGISAError):
            execute_instruction("cg.scalar.div", [1, 0])

    def test_reject_bool_as_number(self):
        with self.assertRaises(CGISAError):
            execute_instruction("cg.scalar.add", [True, 1])

    def test_matmul(self):
        self.assertEqual(execute_instruction("cg.tensor.matmul",
                         [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]),
                         [[19, 22], [43, 50]])

    def test_integer_comparison_is_exact_beyond_float53(self):
        self.assertEqual(verify_compare(2**53, 2**53 + 1)["status"], "FAIL")
        self.assertEqual(verify_compare(True, 1)["status"], "FAIL")
        self.assertEqual(verify_compare(1, True)["status"], "FAIL")
        self.assertEqual(verify_compare(1, 1.0)["status"], "FAIL")

    def test_integer_matmul_preserves_exact_precision(self):
        huge = 2**53 + 1
        self.assertEqual(execute_instruction("cg.tensor.matmul", [[[huge]], [[1]]]),
                         [[huge]])

    def test_matmul_shape_mismatch(self):
        with self.assertRaises(CGISAError):
            execute_instruction("cg.tensor.matmul", [[[1, 2]], [[1, 2]]])

    def test_softmax_is_stable_and_normalized(self):
        result = execute_instruction("cg.tensor.softmax", [[1000, 1001, 1002]])
        self.assertAlmostEqual(sum(result), 1.0)
        self.assertTrue(all(0.0 < x < 1.0 for x in result))

    def test_verifier_rejects_non_finite_tolerances(self):
        with self.assertRaises(CGISAError):
            verify_compare(1.0, 1.0, abs_tol=float("nan"))
        with self.assertRaises(CGISAError):
            verify_compare(1.0, 1.0, rel_tol=float("inf"))

    def test_verifier_tolerance(self):
        self.assertEqual(verify_compare(1.0001, 1.0, abs_tol=0.001)["status"], "PASS")
        self.assertEqual(verify_compare(1.1, 1.0, abs_tol=0.001)["status"], "FAIL")

    def test_program_registers(self):
        program = {"instructions": [
            {"const": 7, "out": "a"},
            {"const": 6, "out": "b"},
            {"op": "cg.scalar.mul", "in": ["a", "b"], "out": "product"},
            {"op": "cg.verify.compare", "in": ["product", "product"], "out": "check"}
        ], "outputs": ["product", "check"]}
        result = execute_program(program)
        self.assertEqual(result["product"], 42)
        self.assertEqual(result["check"]["status"], "PASS")

    def test_reject_unknown_opcode(self):
        with self.assertRaises(CGISAError):
            execute_instruction("cg.native.execute", [])

    def test_ssa_rejects_duplicate_output(self):
        with self.assertRaises(CGISAError):
            execute_program({"instructions": [
                {"const": 1, "out": "x"},
                {"const": 2, "out": "x"}
            ], "outputs": ["x"]})

    def test_ssa_rejects_output_overwriting_input(self):
        with self.assertRaises(CGISAError):
            execute_program({"instructions": [
                {"op": "cg.scalar.add", "in": ["x", "y"], "out": "x"}
            ], "outputs": ["x"]}, {"x": 1, "y": 2})

    def test_ssa_rejects_duplicate_output_names(self):
        with self.assertRaises(CGISAError):
            execute_program({"instructions": [{"const": 1, "out": "x"}],
                             "outputs": ["x", "x"]})

    def test_reject_undefined_register(self):
        with self.assertRaises(CGISAError):
            execute_program({"instructions": [
                {"op": "cg.scalar.add", "in": ["missing", "also_missing"], "out": "x"}
            ], "outputs": ["x"]})


if __name__ == "__main__":
    unittest.main()
