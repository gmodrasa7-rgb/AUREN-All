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

    test_register = index.get("legacy_test_register", {})
    tests = test_register.get("tests", [])
    if test_register.get("expected_count") != 28 or len(tests) != 28:
        raise ArticleIndexError("legacy CF4 register must retain exactly 28 test specifications")
    for number, test in enumerate(tests, 1):
        expected_id = f"CF4-{number:02d}"
        if test.get("id") != expected_id:
            raise ArticleIndexError("legacy CF4 test IDs must be sequential CF4-01..CF4-28")
        if test.get("execution_status") != "NOT_RUN":
            raise ArticleIndexError(f"{article_id} must not be promoted from NOT_RUN")
        if test.get("article_mapping_status") != "UNMAPPED" or test.get("article_ids") != []:
            raise ArticleIndexError(f"{article_id} mapping must remain explicitly UNMAPPED")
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
            if entry["falsification_test_ids"] else "조항별 시험 연결 없음"
        )
        evidence_status = (
            " · ".join(entry["evidence_refs"])
            if entry["evidence_refs"] else "근거 출처 연결 전"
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
<p>근거: {html.escape(evidence_status)}</p>
<p>경쟁 가설: {len(entry['competing_hypotheses'])}개 등록</p>
<p>조항별 반증 시험: {html.escape(test_status)}</p>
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
    unmapped = "".join(
        f'<li><code>{html.escape(test["id"])}</code>: NOT_RUN / UNMAPPED</li>'
        for test in index["legacy_test_register"]["tests"]
    )
    index_body = f"""
<section class="hero"><p class="eyebrow">ARTICLE KNOWLEDGE OBJECTS · SOURCE-LINKED</p>
<h1>OCP-NES v4.0-DRAFT 조항별 색인</h1>
<p>원문에서 확인한 제0조부터 제53조까지 54개 조항을 고유 ID와 고정 줄 범위로 연결합니다. 각 조항은 독립적으로 탐색할 수 있지만, 원문을 복제하거나 정본 지위를 변경하지 않습니다.</p>
<div class="chips"><span>54개 조항</span><span>근거 평가 전</span><span>독립 검증 전</span></div></section>
<section><h2>조항 목록</h2><div class="card-grid">{groups}</div></section>
<section class="provenance"><h2>기존 반증 시험 명세</h2>
<p>기존 레지스트리에 등록된 28개 시험 명세는 조항별 대응관계가 확인되지 않아 임의 배정하지 않았습니다. 전부 NOT_RUN / UNMAPPED로 유지합니다.</p>
<ol>{unmapped}</ol></section>
"""
    (articles_dir / "index.html").write_text(
        _page("OCP-NES 조항별 색인", index_body), encoding="utf-8"
    )

    search_path = output / "search-index.json"
    existing = json.loads(search_path.read_text(encoding="utf-8")) if search_path.exists() else []
    existing_ids = {d.get("id") for d in existing}
    if existing_ids.intersection(d["id"] for d in docs):
        raise ArticleIndexError("article IDs collide with existing site search IDs")
    search_path.write_text(
        json.dumps(existing + docs, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    build_info_path = output / "build-info.json"
    if build_info_path.exists():
        build_info = json.loads(build_info_path.read_text(encoding="utf-8"))
        build_info["article_index"] = str(index_path.relative_to(root))
        build_info["article_count"] = len(docs)
        build_info["legacy_test_count"] = len(index["legacy_test_register"]["tests"])
        build_info["legacy_test_execution_status"] = "NOT_RUN"
        build_info["legacy_test_article_mapping_status"] = "UNMAPPED"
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
        "legacy_test_count": len(index["legacy_test_register"]["tests"]),
        "legacy_test_execution_status": "NOT_RUN",
        "legacy_test_article_mapping_status": "UNMAPPED",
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
