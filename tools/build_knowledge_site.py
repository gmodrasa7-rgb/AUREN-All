#!/usr/bin/env python3
"""Build a read-only, provenance-linked AUREN knowledge site.

Only manifest-listed governance documents are read. Source Markdown remains canonical;
generated HTML and JSON are disposable projections.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import bleach
import markdown

STATUSES = {"baseline", "draft", "policy", "navigation_only", "review_record"}
RELATION_TYPES = {
    "GOVERNED_BY", "SEPARATE_LINEAGE", "INDEXES", "REFERENCES",
    "DERIVED_FROM", "EVIDENCE_FOR", "CONFLICTS_WITH", "SUPERSEDES",
}
ALLOWED_SOURCE_PREFIXES = ("governance/",)
ID_RE = re.compile(r"^[A-Z0-9][A-Z0-9._:-]{0,95}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
ALLOWED_TAGS = {
    "a", "blockquote", "br", "code", "del", "div", "em", "h1", "h2",
    "h3", "h4", "h5", "h6", "hr", "li", "ol", "p", "pre", "span",
    "strong", "table", "tbody", "td", "th", "thead", "tr", "ul",
}
ALLOWED_ATTRIBUTES = {
    "a": ["href", "title"],
    "code": ["class"],
    "div": ["class"],
    "span": ["class"],
    "td": ["align"],
    "th": ["align"],
    "h1": ["id"], "h2": ["id"], "h3": ["id"],
    "h4": ["id"], "h5": ["id"], "h6": ["id"],
}
REPO_URL = "https://github.com/gmodrasa7-rgb/AUREN-All"


class ManifestError(ValueError):
    """Raised when the knowledge manifest violates its integrity contract."""


def git_blob_sha1(data: bytes) -> str:
    """Return Git's SHA-1 for a blob, including the canonical object header."""
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def _safe_source(root: Path, source_path: str) -> Path:
    if not isinstance(source_path, str) or not source_path:
        raise ManifestError("source_path must be a non-empty string")
    normalized = source_path.replace("\\", "/")
    if normalized.startswith("/") or ".." in Path(normalized).parts:
        raise ManifestError(f"unsafe source path: {source_path}")
    if not normalized.startswith(ALLOWED_SOURCE_PREFIXES):
        raise ManifestError(f"source is outside the public governance allowlist: {source_path}")
    resolved = (root / normalized).resolve()
    try:
        resolved.relative_to(root.resolve())
    except ValueError as exc:
        raise ManifestError(f"source escapes repository root: {source_path}") from exc
    if not resolved.is_file():
        raise ManifestError(f"source file does not exist: {source_path}")
    return resolved


def load_and_validate_manifest(root: Path, manifest_path: Path) -> dict:
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ManifestError(f"cannot read manifest: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ManifestError("manifest schema_version must be 1")
    if not isinstance(manifest.get("site_title"), str) or not manifest["site_title"].strip():
        raise ManifestError("site_title is required")
    if manifest.get("repository") != "gmodrasa7-rgb/AUREN-All":
        raise ManifestError("repository must identify the reviewed public AUREN-All source")
    docs = manifest.get("documents")
    if not isinstance(docs, list) or not docs:
        raise ManifestError("documents must be a non-empty list")

    ids: set[str] = set()
    slugs: set[str] = set()
    sources: set[str] = set()
    for doc in docs:
        if not isinstance(doc, dict):
            raise ManifestError("each document entry must be an object")
        required = {
            "id", "slug", "title", "summary", "category", "status",
            "evidence_status", "aliases", "source_path", "source_ref",
            "source_commit", "source_blob_sha", "relations",
        }
        missing = required - set(doc)
        if missing:
            raise ManifestError(f"document is missing fields: {sorted(missing)}")
        if not isinstance(doc["id"], str) or not ID_RE.fullmatch(doc["id"]):
            raise ManifestError(f"invalid document ID: {doc['id']}")
        if not isinstance(doc["slug"], str) or not SLUG_RE.fullmatch(doc["slug"]):
            raise ManifestError(f"invalid slug: {doc['slug']}")
        if doc["id"] in ids or doc["slug"] in slugs:
            raise ManifestError(f"duplicate document ID or slug: {doc['id']}")
        ids.add(doc["id"])
        slugs.add(doc["slug"])
        if doc["status"] not in STATUSES:
            raise ManifestError(f"unsupported status for {doc['id']}: {doc['status']}")
        for key in ("title", "summary", "category", "evidence_status", "source_ref"):
            if not isinstance(doc[key], str) or not doc[key].strip():
                raise ManifestError(f"{doc['id']} requires non-empty {key}")
        if not isinstance(doc["aliases"], list) or not all(isinstance(x, str) for x in doc["aliases"]):
            raise ManifestError(f"{doc['id']} aliases must be a list of strings")
        if not isinstance(doc["source_commit"], str) or not SHA1_RE.fullmatch(doc["source_commit"]):
            raise ManifestError(f"{doc['id']} has an invalid source commit")
        if not isinstance(doc["source_blob_sha"], str) or not SHA1_RE.fullmatch(doc["source_blob_sha"]):
            raise ManifestError(f"{doc['id']} has an invalid Git blob SHA")
        if doc["source_path"] in sources:
            raise ManifestError(f"source path is registered more than once: {doc['source_path']}")
        sources.add(doc["source_path"])
        source = _safe_source(root, doc["source_path"])
        actual_blob = git_blob_sha1(source.read_bytes())
        if actual_blob != doc["source_blob_sha"]:
            raise ManifestError(
                f"source blob SHA mismatch for {doc['id']}: "
                f"expected {doc['source_blob_sha']}, got {actual_blob}"
            )
        if not isinstance(doc["relations"], list):
            raise ManifestError(f"{doc['id']} relations must be a list")

    known_ids = {doc["id"] for doc in docs}
    for doc in docs:
        for relation in doc["relations"]:
            if not isinstance(relation, dict) or set(relation) != {"type", "target"}:
                raise ManifestError(f"invalid relation object in {doc['id']}")
            if relation["type"] not in RELATION_TYPES:
                raise ManifestError(f"unsupported relation type in {doc['id']}: {relation['type']}")
            if relation["target"] not in known_ids:
                raise ManifestError(f"unknown relation target in {doc['id']}: {relation['target']}")
            if relation["target"] == doc["id"]:
                raise ManifestError(f"self relation is not allowed: {doc['id']}")
    return manifest


def _rewrite_local_links(source_text: str, doc: dict, source_to_slug: dict[str, str],
                         repository: str) -> str:
    pattern = re.compile(r'(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')

    def replace(match: re.Match) -> str:
        label, raw_target = match.group(1), match.group(2)
        parts = urlsplit(raw_target)
        if parts.scheme or raw_target.startswith("//") or raw_target.startswith("#"):
            return match.group(0)
        target_path = unquote(parts.path)
        if not target_path:
            return match.group(0)
        resolved = posixpath.normpath(
            posixpath.join(posixpath.dirname(doc["source_path"]), target_path)
        )
        fragment = f"#{parts.fragment}" if parts.fragment else ""
        if resolved in source_to_slug:
            new_target = f"{source_to_slug[resolved]}.html{fragment}"
        else:
            new_target = (
                f"https://github.com/{repository}/blob/"
                f"{quote(doc['source_ref'], safe='/')}/{quote(resolved, safe='/')}{fragment}"
            )
        return f"[{label}]({new_target})"

    return pattern.sub(replace, source_text)


def _render_markdown(text: str) -> tuple[str, str]:
    renderer = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"title": "목차", "permalink": True}},
        output_format="html5",
    )
    rendered = renderer.convert(text)
    cleaned = bleach.clean(
        rendered, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRIBUTES,
        protocols={"http", "https", "mailto"}, strip=True,
    )
    cleaned_toc = bleach.clean(
        renderer.toc, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRIBUTES,
        protocols={"http", "https", "mailto"}, strip=True,
    )
    return cleaned, cleaned_toc


def _plain_text(markup: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", markup)).replace("\u00a0", " ")


def _page(title: str, body: str, depth: int = 0, include_search: bool = False) -> str:
    prefix = "../" if depth else ""
    script = f'<script src="{prefix}assets/search.js" defer></script>' if include_search else ""
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{html.escape(title)} · AUREN</title>
<link rel="stylesheet" href="{prefix}assets/site.css">
{script}
</head>
<body>
<header class="topbar"><a class="brand" href="{prefix}index.html">AUREN <span>지식 백과</span></a>
<nav><a href="{prefix}index.html">문서</a><a href="{prefix}graph.html">관계 지도</a><a href="{prefix}about.html">운영 원칙</a></nav></header>
<main>{body}</main>
<footer>읽기 전용 생성 화면 · 원본과 검증 상태는 각 문서의 출처를 확인하세요.</footer>
</body>
</html>
"""


def build_site(root: Path, manifest_path: Path, output: Path) -> dict:
    manifest = load_and_validate_manifest(root, manifest_path)
    docs = manifest["documents"]
    source_to_slug = {d["source_path"]: d["slug"] for d in docs}
    docs_by_id = {d["id"]: d for d in docs}
    incoming: dict[str, list[tuple[str, str]]] = {d["id"]: [] for d in docs}
    for doc in docs:
        for relation in doc["relations"]:
            incoming[relation["target"]].append((doc["id"], relation["type"]))

    if output.exists():
        shutil.rmtree(output)
    (output / "docs").mkdir(parents=True)
    (output / "assets").mkdir(parents=True)

    search_docs = []
    for doc in docs:
        source = _safe_source(root, doc["source_path"])
        original = source.read_text(encoding="utf-8")
        linked = _rewrite_local_links(original, doc, source_to_slug, manifest["repository"])
        rendered, toc = _render_markdown(linked)
        source_url = (
            f"{REPO_URL}/blob/{quote(doc['source_ref'], safe='/')}/"
            f"{quote(doc['source_path'], safe='/')}"
        )
        related = []
        for relation in doc["relations"]:
            target = docs_by_id[relation["target"]]
            related.append(
                f'<li><span class="relation">{html.escape(relation["type"])}</span> '
                f'<a href="{target["slug"]}.html">{html.escape(target["title"])}</a></li>'
            )
        backlinks = [
            f'<li><span class="relation">{html.escape(kind)}</span> '
            f'<a href="{docs_by_id[source_id]["slug"]}.html">'
            f'{html.escape(docs_by_id[source_id]["title"])}</a></li>'
            for source_id, kind in incoming[doc["id"]]
        ]
        toc_html = f'<aside class="toc"><strong>이 문서의 목차</strong>{toc}</aside>' if toc else ""
        meta = f"""
<section class="metadata">
<div><small>문서 ID</small><strong>{html.escape(doc['id'])}</strong></div>
<div><small>분류</small><strong>{html.escape(doc['category'])}</strong></div>
<div><small>상태</small><strong>{html.escape(doc['status'])}</strong></div>
<div><small>근거 상태</small><strong>{html.escape(doc['evidence_status'])}</strong></div>
</section>
<section class="provenance"><strong>원본 및 계보</strong>
<p><a href="{html.escape(source_url, quote=True)}">GitHub 원본 열기</a></p>
<p>기준 커밋: <code>{html.escape(doc['source_commit'])}</code></p>
<p>Git blob SHA: <code>{html.escape(doc['source_blob_sha'])}</code></p>
<p>경로: <code>{html.escape(doc['source_path'])}</code></p></section>
"""
        relation_html = ""
        if related or backlinks:
            relation_html = '<section class="relations"><h2>연결 문서</h2>'
            if related:
                relation_html += '<h3>이 문서가 가리키는 항목</h3><ul>' + "".join(related) + "</ul>"
            if backlinks:
                relation_html += '<h3>이 문서를 참조하는 항목</h3><ul>' + "".join(backlinks) + "</ul>"
            relation_html += "</section>"
        body = f"""
<div class="breadcrumbs"><a href="../index.html">자료실</a> / {html.escape(doc['category'])}</div>
<header class="doc-header"><p class="eyebrow">{html.escape(doc['id'])}</p>
<h1>{html.escape(doc['title'])}</h1><p class="summary">{html.escape(doc['summary'])}</p>
<div class="chips"><span>{html.escape(doc['status'])}</span><span>{html.escape(doc['category'])}</span></div></header>
{meta}
<div class="article-layout">{toc_html}<article class="prose">{rendered}</article></div>
{relation_html}
"""
        (output / "docs" / f"{doc['slug']}.html").write_text(
            _page(doc["title"], body, depth=1), encoding="utf-8"
        )
        search_docs.append({
            "id": doc["id"], "slug": doc["slug"], "title": doc["title"],
            "summary": doc["summary"], "category": doc["category"],
            "status": doc["status"], "aliases": doc["aliases"],
            "text": _plain_text(rendered),
        })

    categories = sorted({d["category"] for d in docs} | {"OCP-NES 조항", "반증 시험", "역사 시험 명세"})
    statuses = sorted({d["status"] for d in docs} | {"DRAFT", "NOT_RUN", "PROPOSED_REVIEW_REQUIRED", "UNMAPPED_TO_V4"})
    rows = []
    for doc in docs:
        rows.append(
            f'<article class="doc-card"><p class="eyebrow">{html.escape(doc["id"])}</p>'
            f'<h2><a href="docs/{doc["slug"]}.html">{html.escape(doc["title"])}</a></h2>'
            f'<p>{html.escape(doc["summary"])}</p>'
            f'<div class="chips"><span>{html.escape(doc["category"])}</span>'
            f'<span>{html.escape(doc["status"])}</span></div></article>'
        )
    category_options = "".join(f'<option>{html.escape(x)}</option>' for x in categories)
    status_options = "".join(f'<option>{html.escape(x)}</option>' for x in statuses)
    body = f"""
<section class="hero"><p class="eyebrow">READ-ONLY KNOWLEDGE VIEW</p>
<h1>{html.escape(manifest['site_title'])}</h1>
<p>{html.escape(manifest.get('site_notice', ''))}</p></section>
<section class="search-panel">
<label for="q">문서 검색</label><input id="q" type="search" placeholder="제목, 별칭, 요약, 본문 검색">
<div class="filters"><label>분야 <select id="category"><option value="">전체</option>{category_options}</select></label>
<label>상태 <select id="status"><option value="">전체</option>{status_options}</select></label></div>
<p class="hint">현재 검색은 유니코드 정규화 기반 부분 문자열 검색입니다. 한국어 형태소·의미 검색은 아직 구현하지 않았습니다.</p>
<p id="result-count" aria-live="polite"></p><div id="search-results" class="card-grid"></div>
<noscript>검색 기능에는 JavaScript가 필요합니다. 아래 전체 문서 목록을 이용하세요.</noscript>
</section>
<section><h2>전체 문서</h2><div class="card-grid">{''.join(rows)}</div></section>
"""
    (output / "index.html").write_text(
        _page(manifest["site_title"], body, include_search=True), encoding="utf-8"
    )

    graph_rows = []
    for doc in docs:
        outgoing = [
            f'<li>{html.escape(r["type"])} → '
            f'<a href="docs/{docs_by_id[r["target"]]["slug"]}.html">'
            f'{html.escape(docs_by_id[r["target"]]["title"])}</a></li>'
            for r in doc["relations"]
        ]
        incoming_rows = [
            f'<li>← {html.escape(kind)} '
            f'<a href="docs/{docs_by_id[source_id]["slug"]}.html">'
            f'{html.escape(docs_by_id[source_id]["title"])}</a></li>'
            for source_id, kind in incoming[doc["id"]]
        ]
        graph_rows.append(
            f'<section class="doc-card"><h2><a href="docs/{doc["slug"]}.html">'
            f'{html.escape(doc["title"])}</a></h2><p class="eyebrow">{html.escape(doc["id"])}</p>'
            f'<h3>나가는 관계</h3><ul>{"".join(outgoing) or "<li>없음</li>"}</ul>'
            f'<h3>들어오는 관계</h3><ul>{"".join(incoming_rows) or "<li>없음</li>"}</ul></section>'
        )
    graph_body = (
        '<div class="hero"><h1>관계 지도</h1><p>manifest에 명시된 관계만 표시합니다. '
        '자동 추론된 관계가 아닙니다.</p></div><div class="card-grid">'
        + "".join(graph_rows) + "</div>"
    )
    (output / "graph.html").write_text(_page("관계 지도", graph_body), encoding="utf-8")

    about_body = """
<div class="hero"><h1>운영 원칙과 한계</h1></div>
<article class="prose">
<h2>권한</h2><p>Git의 Markdown 원본이 문서 내용의 정본입니다. manifest는 탐색 메타데이터이며, 생성 HTML과 검색 인덱스는 재생성 가능한 파생물입니다.</p>
<h2>공개 범위</h2><p>manifest에 등록된 governance 경로만 읽습니다. 저장소 전체를 크롤링하지 않으며 비공개 저장소나 개인 자료를 가져오지 않습니다.</p>
<h2>검증</h2><p>빌드 시 각 원본의 Git blob SHA-1을 계산해 manifest 값과 대조합니다. 이 검사는 파일 동일성을 확인할 뿐 문서의 진실성·논리적 일관성·법적 효력을 판정하지 않습니다.</p>
<h2>검색</h2><p>검색은 정규화된 부분 문자열 검색입니다. 형태소 분석, 동의어 추론, 의미 검색은 구현되지 않았습니다.</p>
<h2>상태</h2><p>baseline, draft, policy, navigation_only, review_record는 서로 다른 문서 상태입니다. 초안이나 색인을 정본으로 승격하지 않습니다.</p>
<h2>배포</h2><p>이 시범판은 CI 미리보기 artifact만 생성합니다. 자동 공개 배포는 하지 않습니다.</p>
</article>
"""
    (output / "about.html").write_text(_page("운영 원칙", about_body), encoding="utf-8")
    (output / "search-index.json").write_text(
        json.dumps(search_docs, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    (output / "assets" / "search.js").write_text(SEARCH_JS, encoding="utf-8")
    (output / "assets" / "site.css").write_text(SITE_CSS, encoding="utf-8")
    build_record = {
        "schema_version": 1,
        "repository": manifest["repository"],
        "manifest": str(manifest_path.relative_to(root)),
        "document_count": len(docs),
        "sources": [
            {"id": d["id"], "path": d["source_path"], "ref": d["source_ref"],
             "commit": d["source_commit"], "git_blob_sha": d["source_blob_sha"]}
            for d in docs
        ],
        "deployment": "artifact_only",
    }
    (output / "build-info.json").write_text(
        json.dumps(build_record, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return build_record


SEARCH_JS = r"""(() => {
  const norm = (s) => String(s || "").normalize("NFKC").toLocaleLowerCase("ko-KR").replace(/\s+/g, " ").trim();
  const q = document.getElementById("q");
  const category = document.getElementById("category");
  const status = document.getElementById("status");
  const results = document.getElementById("search-results");
  const count = document.getElementById("result-count");
  if (!q || !results) return;
  fetch("search-index.json").then(r => {
    if (!r.ok) throw new Error("검색 인덱스를 불러오지 못했습니다.");
    return r.json();
  }).then(docs => {
    const render = () => {
      const term = norm(q.value);
      const cat = category.value;
      const state = status.value;
      const found = docs.filter(d => {
        if (cat && d.category !== cat) return false;
        if (state && d.status !== state) return false;
        if (!term) return true;
        const hay = norm([d.id, d.title, d.summary, ...(d.aliases || []), d.text].join(" "));
        return hay.includes(term);
      });
      count.textContent = found.length + "개 문서";
      results.replaceChildren();
      for (const d of found) {
        const card = document.createElement("article");
        card.className = "doc-card";
        const heading = document.createElement("h3");
        const link = document.createElement("a");
        link.href = d.href || ("docs/" + encodeURIComponent(d.slug) + ".html");
        link.textContent = d.title;
        heading.append(link);
        const summary = document.createElement("p");
        summary.textContent = d.summary;
        const meta = document.createElement("p");
        meta.className = "eyebrow";
        meta.textContent = d.id + " · " + d.category + " · " + d.status;
        card.append(meta, heading, summary);
        results.append(card);
      }
    };
    q.addEventListener("input", render);
    category.addEventListener("change", render);
    status.addEventListener("change", render);
    render();
  }).catch(err => {
    count.textContent = err.message;
  });
})();"""

SITE_CSS = r"""*{box-sizing:border-box}html{font-family:system-ui,-apple-system,"Noto Sans KR",sans-serif;line-height:1.65}body{margin:0;background:var(--bg,#fff);color:var(--fg,#20242a)}a{color:var(--link,#155eef);text-decoration:none}a:hover{text-decoration:underline}.topbar{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:.8rem max(1rem,calc((100% - 1100px)/2));border-bottom:1px solid #8885;position:sticky;top:0;background:var(--bg,#fff);z-index:5}.brand{font-weight:800;color:inherit}.brand span{font-weight:500}nav{display:flex;gap:1rem}main{max-width:1100px;margin:2rem auto;padding:0 1rem;min-height:75vh}footer{max-width:1100px;margin:auto;padding:2rem 1rem;color:#777;border-top:1px solid #8885}.hero{padding:1.5rem 0 2rem;border-bottom:1px solid #8885;margin-bottom:1.5rem}.hero h1{font-size:clamp(1.7rem,4vw,2.5rem);line-height:1.2}.eyebrow,small,.hint{color:#737b86;font-size:.82rem}.search-panel{padding:1rem;border:1px solid #8885;border-radius:14px;margin:1.5rem 0}.search-panel>label{display:block;font-weight:700;margin-bottom:.4rem}input,select{font:inherit;padding:.7rem;border:1px solid #8888;border-radius:8px;background:var(--bg,#fff);color:inherit}input[type=search]{width:100%}.filters{display:flex;gap:1rem;flex-wrap:wrap;margin-top:.8rem}.filters label{display:flex;gap:.5rem;align-items:center}.card-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:1rem}.doc-card,.metadata,.provenance,.relations{border:1px solid #8885;border-radius:12px;padding:1rem;margin:1rem 0}.doc-card h2,.doc-card h3{margin:.2rem 0}.chips{display:flex;gap:.4rem;flex-wrap:wrap}.chips span,.relation{font-size:.78rem;background:#8882;border-radius:999px;padding:.15rem .55rem}.doc-header{margin:1.5rem 0}.doc-header h1{font-size:clamp(1.8rem,4vw,2.6rem);line-height:1.25}.summary{font-size:1.08rem;color:#68717d}.metadata{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1rem}.metadata div{display:flex;flex-direction:column;gap:.2rem}.provenance code{overflow-wrap:anywhere}.article-layout{display:grid;grid-template-columns:minmax(190px,250px) minmax(0,1fr);gap:2rem;align-items:start}.toc{position:sticky;top:5rem;max-height:70vh;overflow:auto;border:1px solid #8885;border-radius:10px;padding:1rem;font-size:.9rem}.toc ul{padding-left:1.2rem}.prose{min-width:0;overflow-wrap:anywhere}.prose h1,.prose h2,.prose h3{line-height:1.3;margin-top:1.8em}.prose table{border-collapse:collapse;display:block;overflow-x:auto;max-width:100%}.prose th,.prose td{border:1px solid #8887;padding:.5rem;text-align:left}.prose pre{overflow:auto;padding:1rem;background:#8882;border-radius:8px}.prose blockquote{border-left:4px solid #8888;margin-left:0;padding:.2rem 1rem;color:#68717d}.breadcrumbs{color:#737b86;font-size:.85rem}.relations ul{padding-left:1.3rem}@media(max-width:720px){.topbar{align-items:flex-start;flex-direction:column;position:static}nav{flex-wrap:wrap}.article-layout{display:block}.toc{position:static;max-height:none;margin-bottom:1.5rem}}@media(prefers-color-scheme:dark){:root{--bg:#11151b;--fg:#e8edf3;--link:#8ab4ff}}"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    root = args.root.resolve()
    manifest_path = (args.manifest or root / "knowledge/constitution/manifest.json").resolve()
    output = (args.output or root / "dist/knowledge-site").resolve()
    try:
        record = build_site(root, manifest_path, output)
    except ManifestError as exc:
        parser.error(str(exc))
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
