import unittest
from auren_core.research_dependencies import validate_dependency_graph, affected_descendants

class ResearchDependencyTests(unittest.TestCase):
    def test_valid_dag(self):
        records=[{"record_id":"a1","dependencies":[]},{"record_id":"b1","dependencies":["a1"]},{"record_id":"c1","dependencies":["b1"]}]
        self.assertEqual(validate_dependency_graph(records), [])
    def test_missing_dependency(self):
        records=[{"record_id":"a1","dependencies":["missing"]}]
        self.assertTrue(any("missing dependency" in e for e in validate_dependency_graph(records)))
    def test_cycle_detected(self):
        records=[{"record_id":"a1","dependencies":["b1"]},{"record_id":"b1","dependencies":["a1"]}]
        self.assertTrue(any("dependency cycle" in e for e in validate_dependency_graph(records)))
    def test_duplicate_ids_detected(self):
        records=[{"record_id":"a1","dependencies":[]},{"record_id":"a1","dependencies":[]}]
        self.assertTrue(any("duplicate record_id" in e for e in validate_dependency_graph(records)))
    def test_changed_claim_invalidates_transitive_dependants(self):
        records=[{"record_id":"claim-a","dependencies":[]},{"record_id":"claim-b","dependencies":["claim-a"]},{"record_id":"claim-c","dependencies":["claim-b"]},{"record_id":"unrelated","dependencies":[]}]
        self.assertEqual(affected_descendants(["claim-a"],records),["claim-b","claim-c"])
    def test_seeds_excluded_from_affected(self):
        records=[{"record_id":"claim-a","dependencies":["claim-b"]},{"record_id":"claim-b","dependencies":[]}]
        self.assertEqual(affected_descendants(["claim-a"],records),[])
if __name__ == "__main__": unittest.main()
