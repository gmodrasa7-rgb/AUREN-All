import json
import tempfile
import unittest
from pathlib import Path

from tools.build_knowledge_site import (
    ManifestError,
    build_site,
    git_blob_sha1,
    load_and_validate_manifest,
)


class KnowledgeSiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "governance").mkdir()
        self.source = self.root / "governance" / "sample.md"
        self.source.write_text(
            "# 표본 문서\n\n## 핵심\n\n독립성과 근거를 기록합니다.\n",
            encoding="utf-8",
        )
        self.manifest_path = self.root / "manifest.json"
        self.output = self.root / "dist" / "site"
        self.manifest = {
            "schema_version": 1,
            "site_title": "시험 자료실",
            "site_notice": "시험용",
            "repository": "gmodrasa7-rgb/AUREN-All",
            "documents": [{
                "id": "TEST-001",
                "slug": "sample",
                "title": "표본 문서",
                "summary": "검증용 문서",
                "category": "시험",
                "status": "baseline",
                "evidence_status": "시험 데이터",
                "aliases": ["표본"],
                "source_path": "governance/sample.md",
                "source_ref": "main",
                "source_commit": "a" * 40,
                "source_blob_sha": git_blob_sha1(self.source.read_bytes()),
                "relations": [],
            }],
        }
        self.write_manifest()

    def tearDown(self):
        self.temp.cleanup()

    def write_manifest(self):
        self.manifest_path.write_text(
            json.dumps(self.manifest, ensure_ascii=False),
            encoding="utf-8",
        )

    def test_manifest_accepts_exact_allowlisted_source(self):
        loaded = load_and_validate_manifest(self.root, self.manifest_path)
        self.assertEqual(loaded["documents"][0]["id"], "TEST-001")

    def test_source_hash_mismatch_fails_closed(self):
        self.source.write_text("# 바뀐 원문\n", encoding="utf-8")
        with self.assertRaises(ManifestError):
            load_and_validate_manifest(self.root, self.manifest_path)

    def test_path_traversal_is_rejected(self):
        self.manifest["documents"][0]["source_path"] = "../private.md"
        self.write_manifest()
        with self.assertRaises(ManifestError):
            load_and_validate_manifest(self.root, self.manifest_path)

    def test_unknown_relation_target_is_rejected(self):
        self.manifest["documents"][0]["relations"] = [
            {"type": "REFERENCES", "target": "MISSING-001"}
        ]
        self.write_manifest()
        with self.assertRaises(ManifestError):
            load_and_validate_manifest(self.root, self.manifest_path)

    def test_build_creates_page_search_and_graph(self):
        result = build_site(self.root, self.manifest_path, self.output)
        self.assertEqual(result["document_count"], 1)
        self.assertTrue((self.output / "index.html").is_file())
        self.assertTrue((self.output / "docs" / "sample.html").is_file())
        self.assertTrue((self.output / "graph.html").is_file())
        search = json.loads((self.output / "search-index.json").read_text(encoding="utf-8"))
        self.assertEqual(search[0]["id"], "TEST-001")
        page = (self.output / "docs" / "sample.html").read_text(encoding="utf-8")
        self.assertIn("독립성과 근거", page)
        self.assertIn("../assets/site.css", page)

    def test_non_governance_source_is_rejected(self):
        (self.root / "research").mkdir()
        private = self.root / "research" / "private.md"
        private.write_text("x", encoding="utf-8")
        self.manifest["documents"][0]["source_path"] = "research/private.md"
        self.manifest["documents"][0]["source_blob_sha"] = git_blob_sha1(private.read_bytes())
        self.write_manifest()
        with self.assertRaises(ManifestError):
            load_and_validate_manifest(self.root, self.manifest_path)

    def test_markdown_xss_is_sanitized_and_links_backlink(self):
        self.source.write_text(
            '# 표본 문서\n\n<script>alert(1)</script>\n\n'
            '[위험 링크](javascript:alert(1))\n\n[다른 문서](other.md)\n',
            encoding="utf-8",
        )
        other = self.root / "governance" / "other.md"
        other.write_text("# 다른 문서\n\n참조 문서입니다.\n", encoding="utf-8")
        self.manifest["documents"][0]["source_blob_sha"] = git_blob_sha1(
            self.source.read_bytes()
        )
        self.manifest["documents"].append({
            "id": "TEST-002",
            "slug": "other",
            "title": "다른 문서",
            "summary": "역링크 시험용",
            "category": "시험",
            "status": "draft",
            "evidence_status": "시험 데이터",
            "aliases": [],
            "source_path": "governance/other.md",
            "source_ref": "main",
            "source_commit": "b" * 40,
            "source_blob_sha": git_blob_sha1(other.read_bytes()),
            "relations": [{"type": "REFERENCES", "target": "TEST-001"}],
        })
        self.write_manifest()
        build_site(self.root, self.manifest_path, self.output)
        page = (self.output / "docs" / "sample.html").read_text(encoding="utf-8")
        self.assertNotIn("<script", page.lower())
        self.assertNotIn('href="javascript:', page.lower())
        self.assertIn('href="other.html"', page)
        self.assertIn("REFERENCES", page)
        self.assertGreaterEqual(page.count('href="other.html"'), 2)


if __name__ == "__main__":
    unittest.main()
