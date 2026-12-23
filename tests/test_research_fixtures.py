import json
import unittest
from pathlib import Path
from auren_core.research_record import validate_record
from auren_core.research_dependencies import validate_dependency_graph

ROOT = Path(__file__).resolve().parents[1]
CLAIMS = ROOT / "research" / "OCP-NES" / "claims"

class OCPNESResearchFixtureTests(unittest.TestCase):
    def test_claim_records_satisfy_schema(self):
        records=[]
        for path in sorted(CLAIMS.glob("*.json")):
            record=json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(validate_record(record), [], msg=path.name)
            records.append(record)
        self.assertGreaterEqual(len(records), 2)
    def test_claim_dependency_graph_is_closed_and_acyclic(self):
        records=[json.loads(p.read_text(encoding="utf-8")) for p in sorted(CLAIMS.glob("*.json"))]
        self.assertEqual(validate_dependency_graph(records), [])
if __name__ == "__main__": unittest.main()
