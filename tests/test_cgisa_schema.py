import json
import pathlib
import unittest

from jsonschema import Draft202012Validator, ValidationError


ROOT = pathlib.Path(__file__).resolve().parents[1]


class CGISASchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "specs/cgisa-op-v1.schema.json").read_text())
        cls.registry = json.loads((ROOT / "specs/cgisa-registry-v1.json").read_text())
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def test_all_registry_entries_conform(self):
        for operation in self.registry["operations"]:
            self.validator.validate(operation)

    def test_boolean_version_is_rejected_as_integer(self):
        operation = dict(self.registry["operations"][0])
        operation["version"] = True
        with self.assertRaises(ValidationError):
            self.validator.validate(operation)

    def test_unknown_operation_field_is_rejected(self):
        operation = dict(self.registry["operations"][0])
        operation["unexpected"] = "must fail"
        with self.assertRaises(ValidationError):
            self.validator.validate(operation)


if __name__ == "__main__":
    unittest.main()
