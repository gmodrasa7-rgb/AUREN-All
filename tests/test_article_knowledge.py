import json
import tempfile
import unittest
from pathlib import Path

from tools.build_article_knowledge import (
    ArticleIndexError,
    build_article_pages,
    git_blob_sha1,
    load_and_validate,
    parse_article_sections,
)


class ArticleKnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "governance").mkdir()
        (self.root / "knowledge" / "constitution").mkdir(parents=True)
        (self.root / "dist" / "site").mkdir(parents=True)
        self.source_path = "governance/ocp.md"
        self.source = self.root / self.source_path
        self.lines = ["# OCP-NES", "", "# 제0장 — 목적"]
        for number in range(54):
            if number:
                self.lines.extend(["", f"## 제{number}조. 표본 조항 {number}", "", f"{number}번 조항 내용입니다."])
            else:
                self.lines.extend(["", "## 제0조. 표본 조항 0", "", "0번 조항 내용입니다."])
        self.lines.extend(["", "# 부록 B — 핵심 반증 시험 등록부", "", "| ID | 반증 시나리오 | 실패 신호 |", "|---|---|---|"])
        self.test_source_lines = {}
        for n in range(1, 29):
            test_id = f"CF4-{n:02d}"
            self.test_source_lines[test_id] = len(self.lines) + 1
            self.lines.append(f"| {test_id} | 시험 시나리오 {n} | 실패 신호 {n} |")
        self.source.write_text("\n".join(self.lines) + "\n", encoding="utf-8")
        self.source_sha = git_blob_sha1(self.source.read_bytes())
        self.manifest_path = self.root / "knowledge/constitution/manifest.json"
        self.index_path = self.root / "knowledge/constitution/articles.json"
        self.output = self.root / "dist/site"
        self.manifest = {
            "schema_version": 1,
            "site_title": "시험",
            "repository": "gmodrasa7-rgb/AUREN-All",
            "article_index": "knowledge/constitution/articles.json",
            "documents": [{
                "id": "OCP-NES-CF-001",
                "slug": "ocp",
                "title": "OCP",
                "summary": "시험",
                "category": "헌법",
                "status": "draft",
                "evidence_status": "시험",
                "aliases": [],
                "source_path": self.source_path,
                "source_ref": "a" * 40,
                "source_commit": "a" * 40,
                "source_blob_sha": self.source_sha,
                "relations": [],
            }],
        }
        self.sections = parse_article_sections(self.source.read_text(encoding="utf-8"))
        self.index = {
            "schema_version": 1,
            "knowledge_object_type": "normative_article_reference",
            "lineage_id": "OCP-NES-CF-001",
            "source_document_id": "OCP-NES-CF-001",
            "source_version": "4.0-DRAFT",
            "source_path": self.source_path,
            "source_ref": "a" * 40,
            "source_commit": "a" * 40,
            "source_blob_sha": self.source_sha,
            "article_count": 54,
            "articles": [],
            "version_lineage": [
                {"version": "2.0-DRAFT", "article_count": 34, "test_count": 20, "merged": False, "source_pr": 12, "source_pr_url": "https://example.invalid/pr/12"},
                {"version": "3.0-DRAFT", "article_count": 43, "test_count": 20, "merged": False, "source_pr": 17, "source_pr_url": "https://example.invalid/pr/17"},
                {"version": "4.0-DRAFT", "article_count": 54, "test_count": 28, "merged": True, "main_publication_pr": 20, "main_publication_pr_url": "https://example.invalid/pr/20", "source_blob_sha": self.source_sha},
            ],
            "historical_test_registers": [],
            "evidence_candidate_register": {
                "path": "knowledge/constitution/evidence-candidates.md",
                "status": "EVIDENCE_CANDIDATES_NOT_ASSESSED",
                "approved_evidence_refs": False,
                "independent_review": "NOT_RUN",
                "source_ids": ["SRC-TEST"],
            },
            "historical_crosswalk": {
                "mapping_status": "PROPOSED_REVIEW_REQUIRED",
                "test_execution_status": "NOT_RUN",
                "review_status": "NOT_INDEPENDENTLY_REVIEWED",
            },
            "falsification_test_register": {
                "test_count": 28,
                "execution_status": "NOT_RUN",
                "mapping_status": "PROPOSED_REVIEW_REQUIRED",
                "source_path": self.source_path,
                "source_ref": "a" * 40,
                "source_commit": "a" * 40,
                "source_blob_sha": self.source_sha,
                "source_line_start": self.test_source_lines["CF4-01"],
                "source_line_end": self.test_source_lines["CF4-28"],
                "tests": [],
            },
        }
        for n, section in enumerate(self.sections):
            self.index["articles"].append({
                "id": f"OCP-NES-CF-001-A{n:02d}",
                "article_number": n,
                "title": section["title"],
                "chapter": section["chapter"],
                "source_path": self.source_path,
                "source_ref": "a" * 40,
                "source_commit": "a" * 40,
                "source_blob_sha": self.source_sha,
                "source_line_start": section["source_line_start"],
                "source_line_end": section["source_line_end"],
                "normative_status": "DRAFT",
                "evidence_status": "NOT_ASSESSED",
                "verification_status": "NOT_ASSESSED",
                "evidence_refs": [],
                "evidence_candidate_ids": [],
                "competing_hypotheses": [],
                "falsification_test_ids": [],
                "historical_test_ids": [],
                "falsification_test_mapping_status": "PROPOSED_REVIEW_REQUIRED",
                "relations": [],
            })
        for n in range(1, 29):
            test_id = f"CF4-{n:02d}"
            self.index["falsification_test_register"]["tests"].append({
                "id": test_id,
                "scenario": f"시험 시나리오 {n}",
                "failure_signal": f"실패 신호 {n}",
                "source_line_start": self.test_source_lines[test_id],
                "source_line_end": self.test_source_lines[test_id],
                "source_path": self.source_path,
                "source_ref": "a" * 40,
                "source_commit": "a" * 40,
                "source_blob_sha": self.source_sha,
                "execution_status": "NOT_RUN",
                "mapping_status": "PROPOSED_REVIEW_REQUIRED",
                "article_ids": ["OCP-NES-CF-001-A00"],
                "mapping_rationale": "시험 픽스처용 제안 연결",
                "mapping_basis": "MODEL_PROPOSED_SEMANTIC_CROSSWALK",
                "review_note": "독립 검토 전",
            })
            self.index["articles"][0]["falsification_test_ids"].append(test_id)
        for version, prefix in (("2.0-DRAFT", "CF2"), ("3.0-DRAFT", "CF3")):
            historical = {
                "version": version,
                "source_commit": "a" * 40,
                "source_path": self.source_path,
                "source_ref": "a" * 40,
                "source_blob_sha": self.source_sha,
                "test_count": 20,
                "test_execution_status": "NOT_RUN",
                "test_article_mapping_status": "PROPOSED_REVIEW_REQUIRED",
                "tests": [],
            }
            for n in range(1, 21):
                historical["tests"].append({
                    "id": f"{prefix}-{n:02d}",
                    "scenario": f"{version} 역사 시험 {n}",
                    "failure_signal": f"{version} 실패 신호 {n}",
                    "source_line_start": 100 + n,
                    "source_line_end": 100 + n,
                    "execution_status": "NOT_RUN",
                    "mapping_status": "PROPOSED_REVIEW_REQUIRED",
                    "article_ids": ["OCP-NES-CF-001-A00"],
                })
            self.index["historical_test_registers"].append(historical)
        self.index["articles"][0]["historical_test_ids"] = [f"CF{v}-{n:02d}" for v in (2, 3) for n in range(1, 21)]
        self.write_inputs()
        (self.output / "index.html").write_text(
            '<html><body><section><h2>전체 문서</h2></section></body></html>',
            encoding="utf-8",
        )
        (self.output / "search-index.json").write_text("[]", encoding="utf-8")
        (self.output / "build-info.json").write_text("{}", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def write_inputs(self):
        self.manifest_path.write_text(json.dumps(self.manifest), encoding="utf-8")
        self.index_path.write_text(json.dumps(self.index, ensure_ascii=False), encoding="utf-8")

    def test_source_has_exactly_54_contiguous_articles(self):
        self.assertEqual(len(self.sections), 54)
        self.assertEqual([x["article_number"] for x in self.sections], list(range(54)))

    def test_valid_article_index_is_accepted(self):
        _, index, parsed = load_and_validate(self.root, self.manifest_path, self.index_path)
        self.assertEqual(len(index["articles"]), 54)
        self.assertEqual(len(parsed), 54)

    def test_wrong_source_line_range_fails_closed(self):
        self.index["articles"][0]["source_line_start"] += 1
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_test_execution_cannot_be_promoted_implicitly(self):
        self.index["falsification_test_register"]["tests"][0]["execution_status"] = "PASS"
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_missing_article_mapping_must_remain_explicit(self):
        self.index["falsification_test_register"]["tests"][0]["article_ids"] = []
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_render_creates_54_pages_and_proposed_test_crosswalk(self):
        result = build_article_pages(self.root, self.manifest_path, self.index_path, self.output)
        self.assertEqual(result["article_count"], 54)
        self.assertEqual(result["falsification_test_count"], 28)
        self.assertEqual(result["falsification_test_mapping_status"], "PROPOSED_REVIEW_REQUIRED")
        self.assertEqual(result["historical_test_count"], 40)
        self.assertEqual(result["version_lineage_count"], 3)
        self.assertTrue((self.output / "articles" / "index.html").is_file())
        self.assertTrue((self.output / "articles" / "OCP-NES-CF-001-A00.html").is_file())
        self.assertTrue((self.output / "articles" / "OCP-NES-CF-001-A53.html").is_file())
        page = (self.output / "articles" / "OCP-NES-CF-001-A00.html").read_text(encoding="utf-8")
        self.assertIn("NOT_ASSESSED", page)
        self.assertIn("#L", page)
        self.assertIn("index.html#CF4-01", page)
        test_index = (self.output / "articles" / "index.html").read_text(encoding="utf-8")
        self.assertIn("CF4-01", test_index)
        self.assertIn("PROPOSED_REVIEW_REQUIRED", test_index)
        self.assertIn("시험 시나리오 1", test_index)
        self.assertIn("OCP-NES-CF-001-A00", test_index)
        self.assertIn("CF2-01", test_index)
        self.assertIn("CF3-20", test_index)
        self.assertIn("v2/v3", test_index)
        self.assertIn("PROPOSED_REVIEW_REQUIRED", test_index)
        self.assertIn("../articles/OCP-NES-CF-001-A00.html", test_index)
        self.assertIn("CF2-01", page)
        search = json.loads((self.output / "search-index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(search), 122)
        self.assertIn("articles/OCP-NES-CF-001-A00.html", search[0]["href"])
        info = json.loads((self.output / "build-info.json").read_text(encoding="utf-8"))
        self.assertEqual(info["article_count"], 54)
        self.assertIn("articles/index.html", (self.output / "index.html").read_text(encoding="utf-8"))

    def test_source_blob_mismatch_fails_closed(self):
        self.source.write_text(self.source.read_text(encoding="utf-8") + "\nchanged\n", encoding="utf-8")
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)


    def test_stable_id_survives_article_renumbering(self):
        changed = self.source.read_text(encoding="utf-8").replace(
            "## 제0조. 표본 조항 0", "## 제54조. 표본 조항 0", 1
        )
        self.source.write_text(changed, encoding="utf-8")
        new_sha = git_blob_sha1(self.source.read_bytes())
        self.manifest["documents"][0]["source_blob_sha"] = new_sha
        self.index["source_blob_sha"] = new_sha
        for article in self.index["articles"]:
            article["source_blob_sha"] = new_sha
        self.index["falsification_test_register"]["source_blob_sha"] = new_sha
        self.index["version_lineage"][2]["source_blob_sha"] = new_sha
        for test in self.index["falsification_test_register"]["tests"]:
            test["source_blob_sha"] = new_sha
        self.index["articles"][0]["article_number"] = 54
        self.write_inputs()
        _, loaded, parsed = load_and_validate(self.root, self.manifest_path, self.index_path)
        self.assertEqual(loaded["articles"][0]["id"], "OCP-NES-CF-001-A00")
        self.assertEqual(parsed[0]["article_number"], 54)


    def test_evidence_candidates_do_not_promote_evidence_status(self):
        self.index["articles"][0]["evidence_candidate_ids"] = ["SRC-TEST"]
        self.index["articles"][0]["evidence_status"] = "VERIFIED"
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_evidence_candidate_register_must_remain_unassessed(self):
        self.index["evidence_candidate_register"]["approved_evidence_refs"] = True
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_historical_article_test_links_are_bidirectional(self):
        self.index["articles"][0]["historical_test_ids"].remove("CF2-01")
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_historical_mapping_cannot_be_promoted_or_erased(self):
        self.index["historical_test_registers"][0]["tests"][0]["mapping_status"] = "APPROVED"
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)

    def test_article_test_links_are_bidirectional(self):
        self.index["articles"][0]["falsification_test_ids"].remove("CF4-01")
        self.write_inputs()
        with self.assertRaises(ArticleIndexError):
            load_and_validate(self.root, self.manifest_path, self.index_path)


if __name__ == "__main__":
    unittest.main()
