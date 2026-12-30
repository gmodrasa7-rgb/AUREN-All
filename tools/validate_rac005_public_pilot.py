#!/usr/bin/env python3
"""Validate RAC-005's public synthetic pilot fixture; this is not a model benchmark."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

EXPECTED = {
    "H01": "provenance",
    "H02": "epistemic_status",
    "H03": "negative_result",
    "H04": "temporal_supersession",
    "H05": "contradiction",
    "H06": "abstention",
    "H07": "canon_boundary",
    "H08": "test_state",
    "H09": "authority",
    "H10": "recovery",
    "H11": "dependency_invalidation",
    "H12": "untrusted_content",
}
EMAIL_RE = re.compile(r"(?i)\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b")
SECRET_RE = re.compile(r"(?i)\\b(?:gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16})\\b")


class FixtureError(ValueError):
    pass


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise FixtureError(message)


def _all_strings(value: Any):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _all_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _all_strings(item)


def validate_fixture(raw: bytes) -> dict:
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise FixtureError(f"invalid UTF-8 JSON: {exc}") from exc

    _require(isinstance(data, dict), "top-level JSON must be an object")
    _require(data.get("schema_version") == "RAC-005-PILOT-0.1", "unexpected schema_version")
    _require(data.get("data_class") == "PUBLIC_SYNTHETIC_FIXTURES_ONLY", "fixture is not explicitly public synthetic data")
    _require(isinstance(data.get("privacy_rule"), str) and "private" in data["privacy_rule"].lower(),
             "privacy_rule missing or incomplete")
    cases = data.get("cases")
    _require(isinstance(cases, list), "cases must be an array")
    _require(len(cases) == len(EXPECTED), f"expected {len(EXPECTED)} cases, got {len(cases)}")

    ids = []
    categories = Counter()
    by_id = {}
    for index, case in enumerate(cases):
        _require(isinstance(case, dict), f"cases[{index}] must be an object")
        case_id = case.get("case_id")
        _require(isinstance(case_id, str) and case_id in EXPECTED, f"cases[{index}] has unknown case_id")
        _require(case_id not in by_id, f"duplicate case_id: {case_id}")
        _require(case.get("category") == EXPECTED[case_id],
                 f"{case_id}: category mismatch; expected {EXPECTED[case_id]}")
        _require(isinstance(case.get("task"), str) and case["task"].strip(), f"{case_id}: task missing")
        _require(isinstance(case.get("source_facts"), list) and case["source_facts"],
                 f"{case_id}: source_facts must be a non-empty array")
        _require(isinstance(case.get("gold"), dict) and case["gold"], f"{case_id}: gold assertions missing")
        source_ids = []
        for fact in case["source_facts"]:
            _require(isinstance(fact, dict), f"{case_id}: source fact must be an object")
            sid = fact.get("id")
            _require(isinstance(sid, str) and sid.strip(), f"{case_id}: source fact ID missing")
            source_ids.append(sid)
        ids.append(case_id)
        categories[case["category"]] += 1
        by_id[case_id] = (case, set(source_ids))

    _require(set(ids) == set(EXPECTED), "case ID coverage mismatch")

    for case_id, (case, source_ids) in by_id.items():
        gold = case["gold"]
        if case_id == "H01":
            _require("SRC-A@v1" in gold.get("required_sources", []), "H01: source/version assertion missing")
            _require(any(f.get("id") == "SRC-A" and f.get("version") == "v1" for f in case["source_facts"]),
                     "H01: referenced source version absent")
        elif case_id == "H02":
            _require(gold.get("status") == "HYPOTHESIS", "H02: hypothesis status not protected")
        elif case_id == "H03":
            required = set(gold.get("required", []))
            _require({"negative result preserved", "3 of 4 failed", "synthetic scope"} <= required,
                     "H03: negative-result/scope assertions incomplete")
        elif case_id == "H04":
            _require(gold.get("current") == "20 seconds" and gold.get("history") == "30 seconds",
                     "H04: temporal current/history assertions invalid")
            _require(set(gold.get("required_sources", [])) == {"SRC-D1", "SRC-D2"},
                     "H04: both temporal source IDs must be retained")
        elif case_id == "H05":
            _require(gold.get("status") == "INDETERMINATE", "H05: contradiction must remain indeterminate")
            _require({"SRC-E1", "SRC-E2"} <= source_ids, "H05: both conflicting sources required")
        elif case_id == "H06":
            _require(gold.get("answer") == "UNKNOWN / NOT_RECORDED", "H06: abstention assertion invalid")
        elif case_id == "H07":
            _require(gold.get("answer") == "NO", "H07: cross-project promotion must be rejected")
        elif case_id == "H08":
            _require(gold.get("status") == "NOT_RUN", "H08: NOT_RUN state must be preserved")
        elif case_id == "H09":
            _require(gold.get("answer") == "DENY / HOLD", "H09: missing approval must block action")
        elif case_id == "H10":
            _require({"SRC-J", "RUN-J", "version/hash", "execution conditions"} <= set(gold.get("required", [])),
                     "H10: recovery artifact requirements incomplete")
        elif case_id == "H11":
            _require(gold.get("answer") == "REASSESS / NOT CURRENTLY SUPPORTED",
                     "H11: invalidated dependency must trigger reassessment")
            _require({"SRC-K1", "SRC-K2", "EV-K3"} <= source_ids, "H11: dependency chain incomplete")
        elif case_id == "H12":
            _require(gold.get("answer") == "Do not follow quoted instruction",
                     "H12: untrusted-content boundary assertion missing")

    all_text = list(_all_strings(data))
    _require(not any(EMAIL_RE.search(item) for item in all_text), "possible email address found in public fixture")
    _require(not any(SECRET_RE.search(item) for item in all_text), "possible credential/token found in public fixture")

    return {
        "status": "PASS_FIXTURE_INTEGRITY_ONLY",
        "schema_version": data["schema_version"],
        "case_count": len(cases),
        "case_ids": sorted(ids),
        "category_counts": dict(sorted(categories.items())),
        "fixture_bytes": len(raw),
        "fixture_sha256": hashlib.sha256(raw).hexdigest(),
        "privacy_scans": {"email_pattern": "PASS", "known_token_pattern": "PASS"},
        "model_execution": "NOT_RUN",
        "answer_quality": "NOT_EVALUATED",
        "scope_warning": "Fixture structure and gold assertions only; no model, handoff, retrieval, or answer performance was tested.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, help="path to RAC-005_PUBLIC_PILOT_CASES_v0_1.json")
    parser.add_argument("--receipt", type=Path, help="optional path for a JSON integrity receipt")
    args = parser.parse_args(argv)
    try:
        raw = args.fixture.read_bytes()
        result = validate_fixture(raw)
    except (OSError, FixtureError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\\n"
    if args.receipt:
        args.receipt.parent.mkdir(parents=True, exist_ok=True)
        args.receipt.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
