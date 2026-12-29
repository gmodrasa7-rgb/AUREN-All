#!/usr/bin/env python3
"""Validate and render stable, provenance-linked OCP-NES article objects."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

import bleach
import markdown


REPO_URL = "https://github.com/gmodrasa7-rgb/AUREN-All"
ARTICLE_ID = re.compile(r"^OCP-NES-CF-001-A\d{2,}$")
TEST_ID = re.compile(r"^CF4-(\d{2})$")
ALLOWED_TAGS = {
    "a", "blockquote", "br", "code", "del", "div", "em", "h1", "h2",
    "h3", "h4", "h5", "h6", "hr", "li", "ol", "p", "pre", "span",
    "strong", "table", "tbody", "td", "th", "thead", "tr", "ul",
}
ALLOWED_ATTRIBUTES = {"a": ["href", "title"], "code": ["class"], "td": ["align"], "th": ["align"]}


class ArticleIndexError(ValueError):
    pass


def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def _safe_repo_file(root: Path, relative: str) -> Path:
    if not isinstance(relative, str) or not relative or relative.startswith("/"):
        raise ArticleIndexError("invalid repository-relative path")
    if ".." in Path(relative).parts or "\\" in relative:
        raise ArticleIndexError(f"unsafe path: {relative}")
    resolved = (root / relative).resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError as exc:
        raise ArticleIndexError(f"path escapes repository: {relative}") from exc
    if not resolved.is_file():
        raise ArticleIndexError(f"missing file: {relative}")
    return resolved


def parse_article_sections(source_text: str) -> list[dict]:
    lines = source_text.splitlines()
    chapter = "전문"
    found = []
    for index, line in enumerate(lines):
        chapter_match = re.match(r"^# 제(\d+)장\s*[—-]\s*(.+)$", line)
        if chapter_match:
            chapter = f"제{chapter_match.group(1)}장 — {chapter_match.group(2)}"
        match = re.match(r"^## 제(\d+)조[.．]\s*(.+)$", line)
        if not match:
            continue
        number = int(match.group(1))
        end = index + 1
        while end < len(lines):
            if re.match(r"^## 제\d+조[.．]", lines[end]) or re.match(r"^# ", lines[end]):
                break
            end += 1
        found.append({
            "article_number": number,
            "title": match.group(2),
            "chapter": chapter,
            "source_line_start": index + 1,
            "source_line_end": end,
            "body": "\n".join(lines[index:end]).strip(),
        })
    return found


def load_and_validate(root: Path, manifest_path: Path, index_path: Path) -> tuple[dict, dict, list[dict]]:
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        index = json.loads(index_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ArticleIndexError(f"cannot load manifest/article index: {exc}") from exc

    if manifest.get("article_index") != str(index_path.relative_to(root)):
        raise ArticleIndexError("manifest article_index path does not match the loaded index")

    source_doc = next(
        (d for d in manifest.get("documents", []) if d.get("id") == "OCP-NES-CF-001"),
        None,
    )
    if source_doc is None:
        raise ArticleIndexError("OCP-NES source document is not registered in the site manifest")
    required_top = {
        "schema_version": 1,
        "knowledge_object_type": "normative_article_reference",
        "lineage_id": "OCP-NES-CF-001",
        "source_document_id": "OCP-NES-CF-001",
        "source_version": "4.0-DRAFT",
        "source_path": source_doc["source_path"],
        "source_ref": source_doc["source_ref"],
        "source_commit": source_doc["source_commit"],
        "source_blob_sha": source_doc["source_blob_sha"],
        "article_count": 54,
    }
    for key, expected in required_top.items():
        if index.get(key) != expected:
            raise ArticleIndexError(f"article index metadata mismatch: {key}")

    source_path = _safe_repo_file(root, source_doc["source_path"])
    source_bytes = source_path.read_bytes()
    actual_blob = git_blob_sha1(source_bytes)
    if actual_blob != source_doc["source_blob_sha"]:
        raise ArticleIndexError("OCP-NES source Git blob SHA mismatch")
    source_text = source_bytes.decode("utf-8")
    parsed = parse_article_sections(source_text)
    articles = index.get("articles")
    if not isinstance(articles, list) or len(articles) != 54 or len(parsed) != 54:
        raise ArticleIndexError("exactly 54 source articles and 54 index entries are required")

    seen_ids: set[str] = set()
    seen_numbers: set[int] = set()
    for position, (entry, section) in enumerate(zip(articles, parsed)):
        article_id = entry.get("id")
        article_number = entry.get("article_number")
        if not isinstance(article_id, str) or not ARTICLE_ID.fullmatch(article_id):
            raise ArticleIndexError(f"invalid stable article ID at position {position}")
        if article_id in seen_ids:
            raise ArticleIndexError(f"duplicate stable article ID: {article_id}")
        seen_ids.add(article_id)
        if not isinstance(article_number, int) or article_number < 0:
            raise ArticleIndexError(f"{article_id} has an invalid current article number")
        if article_number in seen_numbers:
            raise ArticleIndexError(f"duplicate current article number: {article_number}")
        seen_numbers.add(article_number)
        if article_number != section["article_number"]:
            raise ArticleIndexError(f"{article_id} current article number does not match source")
        if not isinstance(entry.get("predecessor_ids", []), list) or not isinstance(entry.get("successor_ids", []), list):
            raise ArticleIndexError(f"{article_id} requires predecessor_ids and successor_ids lists")
        for key in ("title", "chapter", "source_line_start", "source_line_end"):
            if entry.get(key) != section[key]:
                raise ArticleIndexError(f"{article_id} source {key} mismatch")
        for key in ("source_path", "source_ref", "source_commit", "source_blob_sha"):
            if entry.get(key) != source_doc[key]:
                raise ArticleIndexError(f"{article_id} provenance mismatch: {key}")
        if entry.get("normative_status") != "DRAFT":
            raise ArticleIndexError(f"{article_id} must remain DRAFT")
        if entry.get("evidence_status") != "NOT_ASSESSED":
            raise ArticleIndexError(f"{article_id} evidence status must remain NOT_ASSESSED")
        if entry.get("verification_status") != "NOT_ASSESSED":
            raise ArticleIndexError(f"{article_id} verification status must remain NOT_ASSESSED")
        for key in ("evidence_refs", "competing_hypotheses", "falsification_test_ids", "relations"):
            if not isinstance(entry.get(key), list):
                raise ArticleIndexError(f"{article_id} requires list field {key}")

    test_register = index.get("falsification_test_register", {})
    tests = test_register.get("tests", [])
    if test_register.get("test_count") != 28 or len(tests) != 28:
        raise ArticleIndexError("CF4 register must retain exactly 28 source-backed test specifications")
    if test_register.get("execution_status") != "NOT_RUN":
        raise ArticleIndexError("CF4 execution status must remain NOT_RUN")
    if test_register.get("mapping_status") != "PROPOSED_REVIEW_REQUIRED":
        raise ArticleIndexError("CF4 mapping status must remain explicitly provisional")
    for key in ("source_path", "source_ref", "source_commit", "source_blob_sha"):
        if test_register.get(key) != source_doc[key]:
            raise ArticleIndexError(f"CF4 register provenance mismatch: {key}")

    known_article_ids = {entry["id"] for entry in articles}
    expected_links = {entry["id"]: [] for entry in articles}
    source_lines = source_text.splitlines()
    for number, test in enumerate(tests, 1):
        expected_id = f"CF4-{number:02d}"
        if test.get("id") != expected_id:
            raise ArticleIndexError("CF4 test IDs must be sequential CF4-01..CF4-28")
        if test.get("execution_status") != "NOT_RUN":
            raise ArticleIndexError(f"{expected_id} must not be promoted from NOT_RUN")
        if test.get("mapping_status") != "PROPOSED_REVIEW_REQUIRED":
            raise ArticleIndexError(f"{expected_id} mapping must remain provisional")
        if not isinstance(test.get("scenario"), str) or not test["scenario"].strip():
            raise ArticleIndexError(f"{expected_id} scenario is required")
        if not isinstance(test.get("failure_signal"), str) or not test["failure_signal"].strip():
            raise ArticleIndexError(f"{expected_id} failure signal is required")
        if not isinstance(test.get("article_ids"), list) or not test["article_ids"]:
            raise ArticleIndexError(f"{expected_id} requires at least one proposed article link")
        if not isinstance(test.get("mapping_rationale"), str) or not test["mapping_rationale"].strip():
            raise ArticleIndexError(f"{expected_id} mapping rationale is required")
        if test.get("mapping_basis") != "MODEL_PROPOSED_SEMANTIC_CROSSWALK":
            raise ArticleIndexError(f"{expected_id} mapping basis must remain explicit")
        for key in ("source_path", "source_ref", "source_commit", "source_blob_sha"):
            if test.get(key) != source_doc[key]:
                raise ArticleIndexError(f"{expected_id} provenance mismatch: {key}")
        start, end = test.get("source_line_start"), test.get("source_line_end")
        if not isinstance(start, int) or start < 1 or end != start or start > len(source_lines):
            raise ArticleIndexError(f"{expected_id} has an invalid source line range")
        row = source_lines[start - 1]
        expected_row = f"| {expected_id} | {test['scenario']} | {test['failure_signal']} |"
        if row != expected_row:
            raise ArticleIndexError(f"{expected_id} source row does not match the indexed scenario")
        for article_id in test["article_ids"]:
            if article_id not in known_article_ids:
                raise ArticleIndexError(f"{expected_id} references unknown article {article_id}")
            expected_links[article_id].append(expected_id)

    for entry in articles:
        if entry.get("falsification_test_mapping_status") != "PROPOSED_REVIEW_REQUIRED":
            raise ArticleIndexError(f"{entry['id']} test mapping must remain provisional")
        if entry.get("falsification_test_ids") != expected_links[entry["id"]]:
            raise ArticleIndexError(f"{entry['id']} article/test cross-links are not bidirectional")

    historical_registers = index.get("historical_test_registers", [])
    expected_history = [("2.0-DRAFT", "CF2", 20), ("3.0-DRAFT", "CF3", 20)]
    if len(historical_registers) != 2:
        raise ArticleIndexError("v2/v3 historical test registers must both be preserved")
    expected_historical_links = {article_id: [] for article_id in known_article_ids}
    for history, (version, prefix, count) in zip(historical_registers, expected_history):
        if history.get("version") != version or history.get("test_count") != count:
            raise ArticleIndexError(f"{version} historical test register metadata mismatch")
        if history.get("test_execution_status") != "NOT_RUN":
            raise ArticleIndexError(f"{version} historical tests must remain NOT_RUN")
        if history.get("test_article_mapping_status") != "PROPOSED_REVIEW_REQUIRED":
            raise ArticleIndexError(f"{version} historical mapping must remain provisional")
        tests = history.get("tests", [])
        if len(tests) != count:
            raise ArticleIndexError(f"{version} must retain {count} historical test specs")
        for number, test in enumerate(tests, 1):
            expected_test_id = f"{prefix}-{number:02d}"
            if test.get("id") != expected_test_id:
                raise ArticleIndexError(f"{version} historical test IDs are not sequential")
            if test.get("execution_status") != "NOT_RUN":
                raise ArticleIndexError(f"{expected_test_id} cannot be promoted from NOT_RUN")
            if test.get("mapping_status") != "PROPOSED_REVIEW_REQUIRED":
                raise ArticleIndexError(f"{expected_test_id} historical mapping must remain provisional")
            if not isinstance(test.get("article_ids"), list) or not test["article_ids"]:
                raise ArticleIndexError(f"{expected_test_id} requires proposed v4 article links")
            for article_id in test["article_ids"]:
                if article_id not in known_article_ids:
                    raise ArticleIndexError(f"{expected_test_id} references unknown v4 article {article_id}")
                expected_historical_links[article_id].append(expected_test_id)
            if not test.get("scenario") or not test.get("failure_signal"):
                raise ArticleIndexError(f"{expected_test_id} requires scenario and failure signal")
            if not isinstance(test.get("source_line_start"), int) or test["source_line_start"] < 1:
                raise ArticleIndexError(f"{expected_test_id} requires a source line reference")

    for entry in articles:
        if entry.get("historical_test_ids") != expected_historical_links[entry["id"]]:
            raise ArticleIndexError(f"{entry['id']} historical article/test links are not bidirectional")
    crosswalk = index.get("historical_crosswalk", {})
    if crosswalk.get("mapping_status") != "PROPOSED_REVIEW_REQUIRED" or crosswalk.get("test_execution_status") != "NOT_RUN":
        raise ArticleIndexError("historical crosswalk must remain provisional and NOT_RUN")
    if crosswalk.get("review_status") != "NOT_INDEPENDENTLY_REVIEWED":
        raise ArticleIndexError("historical crosswalk review status must remain explicit")

    evidence_register = index.get("evidence_candidate_register", {})
    evidence_candidate_path = evidence_register.get("path")
    if evidence_register.get("status") != "EVIDENCE_CANDIDATES_NOT_ASSESSED":
        raise ArticleIndexError("evidence candidates must remain NOT_ASSESSED")
    if evidence_register.get("approved_evidence_refs") is not False:
        raise ArticleIndexError("evidence candidates cannot be promoted to approved evidence")
    if evidence_register.get("independent_review") != "NOT_RUN":
        raise ArticleIndexError("evidence candidate review status must remain NOT_RUN")
    source_ids = evidence_register.get("source_ids", [])
    if not isinstance(source_ids, list) or len(source_ids) != len(set(source_ids)) or not source_ids:
        raise ArticleIndexError("evidence candidate source IDs must be a non-empty unique list")
    if not isinstance(evidence_candidate_path, str) or not evidence_candidate_path.startswith("knowledge/constitution/"):
        raise ArticleIndexError("evidence candidate register path is invalid")
    for entry in articles:
        if not isinstance(entry.get("evidence_candidate_ids"), list):
            raise ArticleIndexError(f"{entry['id']} evidence_candidate_ids must be a list")
        if any(candidate_id not in source_ids for candidate_id in entry["evidence_candidate_ids"]):
            raise ArticleIndexError(f"{entry['id']} references an unknown evidence candidate")
        if entry.get("evidence_candidate_ids") and entry.get("evidence_status") != "NOT_ASSESSED":
            raise ArticleIndexError(f"{entry['id']} candidate evidence cannot promote evidence status")

    lineage = index.get("version_lineage", [])
    if [v.get("version") for v in lineage] != ["2.0-DRAFT", "3.0-DRAFT", "4.0-DRAFT"]:
        raise ArticleIndexError("v2/v3/v4 version lineage must remain ordered")
    if [v.get("article_count") for v in lineage] != [34, 43, 54]:
        raise ArticleIndexError("historical article counts must remain 34/43/54")
    if lineage[0].get("merged") is not False or lineage[1].get("merged") is not False:
        raise ArticleIndexError("v2/v3 draft PRs must not be represented as merged")
    if lineage[2].get("merged") is not True or lineage[2].get("source_blob_sha") != source_doc["source_blob_sha"]:
        raise ArticleIndexError("v4 main lineage does not match the current source")
    return manifest, index, parsed


def _render_markdown(text: str) -> str:
    rendered = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )
    return bleach.clean(
        rendered,
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols={"http", "https", "mailto"},
        strip=True,
    )


def _page(title: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="ko">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark"><title>{html.escape(title)} · AUREN</title>
<link rel="stylesheet" href="../assets/site.css"></head>
<body><header class="topbar"><a class="brand" href="../index.html">AUREN <span>지식 백과</span></a>
<nav><a href="../index.html">자료실</a><a href="index.html">조항별 색인</a><a href="../graph.html">관계 지도</a></nav></header>
<main>{body}</main><footer>조항 객체는 원문을 대체하지 않는 출처 연결용 파생 자료입니다.</footer></body></html>"""


def build_article_pages(root: Path, manifest_path: Path, index_path: Path, output: Path) -> dict:
    manifest, index, parsed = load_and_validate(root, manifest_path, index_path)
    articles_dir = output / "articles"
    articles_dir.mkdir(parents=True, exist_ok=True)
    docs = []
    grouped: dict[str, list[str]] = {}
    for entry, section in zip(index["articles"], parsed):
        number = entry["article_number"]
        article_id = entry["id"]
        source_url = (
            f"{REPO_URL}/blob/{quote(entry['source_ref'], safe='/')}/"
            f"{quote(entry['source_path'], safe='/')}"
            f"#L{entry['source_line_start']}-L{entry['source_line_end']}"
        )
        article_body = _render_markdown(section["body"])
        article_text = section["body"]
        article_hash = hashlib.sha256(article_text.encode("utf-8")).hexdigest()
        test_status = (
            " · ".join(entry["falsification_test_ids"])
            if entry["falsification_test_ids"] else "제안된 시험 연결 없음"
        )
        test_links_html = (
            " · ".join(
                f'<a href="index.html#{html.escape(test_id)}">{html.escape(test_id)}</a>'
                for test_id in entry["falsification_test_ids"]
            )
            if entry["falsification_test_ids"] else "제안된 시험 연결 없음"
        )
        historical_test_links_html = (
            " · ".join(
                f'<a href="index.html#{html.escape(test_id)}">{html.escape(test_id)}</a>'
                for test_id in entry["historical_test_ids"]
            )
            if entry["historical_test_ids"] else "과거 시험 연결 없음"
        )
        evidence_status = (
            " · ".join(entry["evidence_refs"])
            if entry["evidence_refs"] else "근거 출처 연결 전"
        )
        evidence_candidates = (
            " · ".join(entry["evidence_candidate_ids"])
            if entry["evidence_candidate_ids"] else "근거 후보 조사 전"
        )
        body = f"""
<div class="breadcrumbs"><a href="../index.html">자료실</a> / <a href="index.html">조항별 색인</a> / {html.escape(entry['chapter'])}</div>
<header class="doc-header"><p class="eyebrow">{html.escape(article_id)}</p>
<h1>제{number}조. {html.escape(entry['title'])}</h1>
<p class="summary">{html.escape(entry['chapter'])}</p>
<div class="chips"><span>DRAFT</span><span>근거: NOT_ASSESSED</span><span>검증: NOT_ASSESSED</span></div></header>
<section class="metadata">
<div><small>고유 조항 ID</small><strong>{html.escape(article_id)}</strong></div>
<div><small>근거 상태</small><strong>NOT_ASSESSED</strong></div>
<div><small>검증 상태</small><strong>NOT_ASSESSED</strong></div>
<div><small>반증 시험 연결</small><strong>{html.escape(test_status)}</strong></div>
</section>
<section class="provenance"><strong>원문 출처</strong>
<p><a href="{html.escape(source_url, quote=True)}">고정 커밋의 원문 조항 및 줄 범위 열기</a></p>
<p>기준 커밋: <code>{html.escape(entry['source_commit'])}</code></p>
<p>원본 Git blob SHA: <code>{html.escape(entry['source_blob_sha'])}</code></p>
<p>조항 본문 SHA-256: <code>{article_hash}</code></p>
<p>원문 줄: <code>{entry['source_line_start']}-{entry['source_line_end']}</code></p>
</section>
<section class="provenance"><strong>연구 연결 상태</strong>
<p>검토된 근거: {html.escape(evidence_status)}</p>
<p>미평가 근거 후보: {html.escape(evidence_candidates)}</p>
<p>경쟁 가설: {len(entry['competing_hypotheses'])}개 등록</p>
<p>v4 반증 시험: {test_links_html}</p>
<p>과거 v2/v3 시험: {historical_test_links_html}</p>
<p>과거 시험 연결 상태: PROPOSED_REVIEW_REQUIRED · 독립 승인 전</p>
<p>시험 실행 상태: NOT_RUN</p>
<p>관계: {len(entry['relations'])}개 명시</p>
<p>이 페이지는 조항 전문을 원문에서 읽어 표시합니다. 별도 사본을 정본으로 취급하지 않습니다.</p>
</section>
<article class="prose">{article_body}</article>
"""
        (articles_dir / f"{article_id}.html").write_text(
            _page(f"제{number}조 {entry['title']}", body), encoding="utf-8"
        )
        grouped.setdefault(entry["chapter"], []).append(
            f'<li><a href="{article_id}.html">제{number}조. {html.escape(entry["title"])}</a>'
            f' <span class="eyebrow">{html.escape(article_id)}</span></li>'
        )
        docs.append({
            "id": article_id,
            "slug": article_id,
            "href": f"articles/{article_id}.html",
            "title": f"제{number}조. {entry['title']}",
            "summary": entry["chapter"],
            "category": "OCP-NES 조항",
            "status": "DRAFT",
            "aliases": [article_id, f"제{number}조"],
            "text": article_text,
        })

    groups = "".join(
        f'<section class="doc-card"><h2>{html.escape(chapter)}</h2><ol>{"".join(items)}</ol></section>'
        for chapter, items in grouped.items()
    )
    test_rows = []
    test_search_docs = []
    for test in index["falsification_test_register"]["tests"]:
        links = " · ".join(
            f'<a href="{article_id}.html">{html.escape(article_id)}</a>'
            for article_id in test["article_ids"]
        )
        test_rows.append(
            f'<li id="{html.escape(test["id"])}"><strong><code>{html.escape(test["id"])}</code> '
            f'{html.escape(test["scenario"])}</strong>'
            f'<p>실패 신호: {html.escape(test["failure_signal"])}</p>'
            f'<p>조항 연결 제안: {links}</p>'
            f'<p>실행: NOT_RUN · 매핑: PROPOSED_REVIEW_REQUIRED</p>'
            f'<p>매핑 근거: {html.escape(test["mapping_rationale"])}</p></li>'
        )
        test_search_docs.append({
            "id": test["id"], "slug": test["id"],
            "href": f"articles/index.html#{test['id']}",
            "title": f"{test['id']} · {test['scenario']}",
            "summary": test["failure_signal"], "category": "반증 시험",
            "status": "PROPOSED_REVIEW_REQUIRED",
            "aliases": [test["id"], "OCP-NES v4.0-DRAFT"],
            "text": test["scenario"] + " " + test["failure_signal"] + " " + test["mapping_rationale"],
        })
    test_rows_html = "".join(test_rows)

    lineage_rows = []
    for version in index["version_lineage"]:
        pr_number = version.get("source_pr") or version.get("main_publication_pr")
        pr_url = version.get("source_pr_url") or version.get("main_publication_pr_url")
        state = "main 반영" if version["merged"] else "Draft / 미병합"
        lineage_rows.append(
            f'<li><strong>{html.escape(version["version"])}</strong> · '
            f'{version["article_count"]}개 조항 · {version["test_count"]}개 시험 · '
            f'{html.escape(state)} · <a href="{html.escape(pr_url, quote=True)}">PR #{pr_number}</a></li>'
        )
    lineage_rows_html = "".join(lineage_rows)

    historical_rows = []
    historical_search_docs = []
    for history in index["historical_test_registers"]:
        for test in history["tests"]:
            historical_source_url = (
                f'{REPO_URL}/blob/{quote(history["source_commit"], safe="/")}/'
                f'{quote(history["source_path"], safe="/")}'
                f'#L{test["source_line_start"]}-L{test["source_line_end"]}'
            )
            historical_article_links = " · ".join(
                '<a href="../articles/' + html.escape(article_id) + '.html">' +
                html.escape(article_id) + '</a>'
                for article_id in test["article_ids"]
            )
            historical_rows.append(
                f'<li id="{html.escape(test["id"])}"><strong><code>{html.escape(test["id"])}</code> '
                f'{html.escape(test["scenario"])}</strong>'
                f'<p>실패 신호: {html.escape(test["failure_signal"])}</p>'
                f'<p>버전: {html.escape(history["version"])} · NOT_RUN · PROPOSED_REVIEW_REQUIRED · '
                f'<a href="{html.escape(historical_source_url, quote=True)}">원문 시험 행</a></p>'
                f'<p>제안된 v4 조항: {historical_article_links}</p></li>'
            )
            historical_search_docs.append({
                "id": test["id"], "slug": test["id"],
                "href": f"articles/index.html#{test['id']}",
                "title": f"{test['id']} · {test['scenario']}",
                "summary": test["failure_signal"], "category": "역사 시험 명세",
                "status": "PROPOSED_REVIEW_REQUIRED",
                "aliases": [test["id"], history["version"]],
                "text": test["scenario"] + " " + test["failure_signal"] + " " + " ".join(test["article_ids"]),
            })
    historical_rows_html = "".join(historical_rows)
    index_body = f"""
<section class="hero"><p class="eyebrow">ARTICLE KNOWLEDGE OBJECTS · SOURCE-LINKED</p>
<h1>OCP-NES v4.0-DRAFT 조항별 색인</h1>
<p>원문에서 확인한 제0조부터 제53조까지 54개 조항을 고유 ID와 고정 줄 범위로 연결합니다. 각 조항은 독립적으로 탐색할 수 있지만, 원문을 복제하거나 정본 지위를 변경하지 않습니다.</p>
<div class="chips"><span>54개 조항</span><span>근거 평가 전</span><span>독립 검증 전</span></div></section>
<section><h2>조항 목록</h2><div class="card-grid">{groups}</div></section>
<section class="provenance"><h2>버전 계보</h2>
<p>v2/v3은 별도 Draft PR로 보존되어 있으며 main에 병합되지 않았습니다. v4는 PR #20으로 main에 수록됐지만 문서 자체의 상태는 DRAFT입니다.</p>
<ol>{lineage_rows_html}</ol></section>
<section class="provenance"><h2>CF4 반증 시험 28개</h2>
<p>시나리오와 실패 신호는 v4 원문 부록 B에서 직접 회수했습니다. 조항 연결은 의미 대조로 작성한 제안이며 독립 검토 전입니다. 시험은 모두 NOT_RUN입니다.</p>
<ol>{test_rows_html}</ol></section>
<section class="provenance"><h2>역사적 반증 시험 명세</h2>
<p>v2의 CF2-01~20과 v3의 CF3-01~20을 원본 Draft 커밋에서 회수했습니다. v4 조항 연결은 의미 대조에 따른 제안이며 독립 검토 전입니다. 모든 연결은 PROPOSED_REVIEW_REQUIRED, 실행 상태는 NOT_RUN입니다.</p>
<ol>{historical_rows_html}</ol></section>
"""
    (articles_dir / "index.html").write_text(
        _page("OCP-NES 조항별 색인", index_body), encoding="utf-8"
    )

    search_path = output / "search-index.json"
    existing = json.loads(search_path.read_text(encoding="utf-8")) if search_path.exists() else []
    existing_ids = {d.get("id") for d in existing}
    if existing_ids.intersection(d["id"] for d in docs):
        raise ArticleIndexError("article IDs collide with existing site search IDs")
    all_search_docs = docs + test_search_docs + historical_search_docs
    if existing_ids.intersection(d["id"] for d in all_search_docs):
        raise ArticleIndexError("article/test IDs collide with existing site search IDs")
    search_path.write_text(
        json.dumps(existing + all_search_docs, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    build_info_path = output / "build-info.json"
    if build_info_path.exists():
        build_info = json.loads(build_info_path.read_text(encoding="utf-8"))
        build_info["article_index"] = str(index_path.relative_to(root))
        build_info["article_count"] = len(docs)
        build_info["falsification_test_count"] = len(index["falsification_test_register"]["tests"])
        build_info["falsification_test_execution_status"] = "NOT_RUN"
        build_info["falsification_test_mapping_status"] = "PROPOSED_REVIEW_REQUIRED"
        build_info["historical_test_count"] = sum(len(h["tests"]) for h in index["historical_test_registers"])
        build_info["historical_test_execution_status"] = "NOT_RUN"
        build_info["historical_test_mapping_status"] = "PROPOSED_REVIEW_REQUIRED"
        build_info["version_lineage_count"] = len(index["version_lineage"])
        build_info_path.write_text(
            json.dumps(build_info, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    root_index = output / "index.html"
    if root_index.exists():
        content = root_index.read_text(encoding="utf-8")
        marker = '<section><h2>전체 문서</h2>'
        link = (
            '<section class="provenance"><h2>조항별 추적</h2>'
            '<p><a href="articles/index.html">OCP-NES v4.0-DRAFT 54개 조항 색인 열기</a></p></section>'
        )
        if marker not in content:
            raise ArticleIndexError("root index insertion point not found")
        content = content.replace(marker, link + marker, 1)
        root_index.write_text(content, encoding="utf-8")
    return {
        "article_count": len(docs),
        "falsification_test_count": len(index["falsification_test_register"]["tests"]),
        "falsification_test_execution_status": "NOT_RUN",
        "falsification_test_mapping_status": "PROPOSED_REVIEW_REQUIRED",
        "historical_test_count": sum(len(h["tests"]) for h in index["historical_test_registers"]),
        "historical_test_execution_status": "NOT_RUN",
        "historical_test_mapping_status": "UNMAPPED_TO_V4",
        "version_lineage_count": len(index["version_lineage"]),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--index", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    root = args.root.resolve()
    manifest = (args.manifest or root / "knowledge/constitution/manifest.json").resolve()
    index = (args.index or root / "knowledge/constitution/ocp-nes-v4-articles.json").resolve()
    output = (args.output or root / "dist/knowledge-site").resolve()
    try:
        result = build_article_pages(root, manifest, index, output)
    except ArticleIndexError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
