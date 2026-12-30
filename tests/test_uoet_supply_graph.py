import importlib.util
import unittest
from pathlib import Path

_MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "research" / "OCP-NES" / "models" / "uoet_supply_graph.py"
)
_SPEC = importlib.util.spec_from_file_location("uoet_supply_graph", _MODULE_PATH)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

all_targets_reachable = _MODULE.all_targets_reachable
reachable = _MODULE.reachable
single_node_cut_candidates = _MODULE.single_node_cut_candidates


class UOETSupplyGraphTests(unittest.TestCase):
    def setUp(self):
        self.nodes = [
            "raw_origin",
            "shared_refiner",
            "chemical_supplier_a",
            "chemical_supplier_b",
            "media_site_a",
            "media_site_b",
            "cell_process_a",
            "cell_process_b",
            "unknown_backup",
        ]
        self.edges = [
            {"source": "raw_origin", "target": "shared_refiner", "status": "SYNTHETIC"},
            {"source": "shared_refiner", "target": "chemical_supplier_a", "status": "SYNTHETIC"},
            {"source": "shared_refiner", "target": "chemical_supplier_b", "status": "SYNTHETIC"},
            {"source": "chemical_supplier_a", "target": "media_site_a", "status": "SYNTHETIC"},
            {"source": "chemical_supplier_b", "target": "media_site_b", "status": "SYNTHETIC"},
            {"source": "media_site_a", "target": "cell_process_a", "status": "SYNTHETIC"},
            {"source": "media_site_b", "target": "cell_process_b", "status": "SYNTHETIC"},
            {"source": "unknown_backup", "target": "media_site_a", "status": "UNKNOWN"},
        ]
        self.sources = ["raw_origin"]
        self.targets = ["cell_process_a", "cell_process_b"]

    def test_synthetic_baseline_reaches_both_targets(self):
        self.assertTrue(all_targets_reachable(
            self.nodes, self.edges, self.sources, self.targets, mode="synthetic"
        ))

    def test_shared_upstream_node_is_single_node_cut(self):
        candidates = single_node_cut_candidates(
            self.nodes, self.edges, self.sources, self.targets, mode="synthetic"
        )
        self.assertIn("shared_refiner", candidates)
        self.assertEqual(len(candidates), 5)

    def test_unknown_edge_is_not_a_backup_path(self):
        self.assertEqual(
            reachable(
                self.nodes, self.edges, self.sources, self.targets,
                mode="synthetic", removed={"shared_refiner"}
            ),
            set(),
        )

    def test_observed_mode_does_not_consume_synthetic_edges(self):
        self.assertEqual(
            reachable(
                self.nodes, self.edges, self.sources, self.targets, mode="observed"
            ),
            set(),
        )

    def test_rejects_mixed_or_undeclared_graph_nodes(self):
        with self.assertRaises(ValueError):
            reachable(
                self.nodes, self.edges + [{
                    "source": "raw_origin", "target": "cell_process_a",
                    "status": "UNVERIFIED_GUESS"
                }], self.sources, self.targets, mode="synthetic"
            )
        with self.assertRaises(ValueError):
            reachable(
                self.nodes, self.edges + [{
                    "source": "missing", "target": "cell_process_a",
                    "status": "SYNTHETIC"
                }], self.sources, self.targets, mode="synthetic"
            )


if __name__ == "__main__":
    unittest.main()
