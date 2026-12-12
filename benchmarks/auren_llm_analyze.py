"""Summarize hash-verified AUREN LLM evidence ledgers."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import defaultdict
from pathlib import Path
from typing import Any

from benchmarks.auren_llm_runner import BenchmarkError, verify_ledger


def wilson_interval(successes: int, total: int, z: float = 1.959963984540054) -> list[float] | None:
    if total <= 0:
        return None
    p = successes / total
    z2 = z * z
    denominator = 1.0 + z2 / total
    center = p + z2 / (2.0 * total)
    margin = z * math.sqrt((p * (1.0 - p) / total) + z2 / (4.0 * total * total))
    return [max(0.0, (center - margin) / denominator),
            min(1.0, (center + margin) / denominator)]


def percentile(values: list[float], q: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = max(0, math.ceil(q * len(ordered)) - 1)
    return ordered[index]


def load_verified_records(path: str | Path) -> list[dict[str, Any]]:
    verify_ledger(path)
    records = []
    for line_no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise BenchmarkError(f"invalid ledger JSON at line {line_no}") from exc
        records.append(row)
    return records


def exact_mcnemar_p(discordant_a: int, discordant_b: int) -> float | None:
    n = discordant_a + discordant_b
    if n == 0:
        return None
    tail = sum(math.comb(n, k) for k in range(min(discordant_a, discordant_b) + 1))
    return min(1.0, 2.0 * tail / (2 ** n))


def summarize(records: list[dict[str, Any]]) -> dict[str, Any]:
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in records:
        groups[(row.get("model_id", "UNKNOWN"), row.get("track", "UNKNOWN"))].append(row)

    summaries = []
    for (model, track), rows in sorted(groups.items()):
        outcomes = [r.get("result") for r in rows]
        passes, fails, errors = outcomes.count("PASS"), outcomes.count("FAIL"), outcomes.count("ERROR")
        latencies = [float(r["latency_ms"]) for r in rows
                     if isinstance(r.get("latency_ms"), (int, float))
                     and math.isfinite(float(r["latency_ms"]))]
        speeds = [float(r["tokens_per_second"]) for r in rows
                  if isinstance(r.get("tokens_per_second"), (int, float))
                  and math.isfinite(float(r["tokens_per_second"]))]
        total_cost = sum(float(r.get("cost_usd") or 0.0) for r in rows)
        token_in = [r["input_tokens"] for r in rows if isinstance(r.get("input_tokens"), int)]
        token_out = [r["output_tokens"] for r in rows if isinstance(r.get("output_tokens"), int)]
        summaries.append({
            "model_id": model,
            "track": track,
            "attempts": len(rows),
            "distinct_tasks": len({r.get("task_id") for r in rows}),
            "pass": passes,
            "fail": fails,
            "error": errors,
            "attempt_pass_rate": passes / (passes + fails) if passes + fails else None,
            "attempt_pass_wilson_95": wilson_interval(passes, passes + fails),
            "latency_ms_p50": percentile(latencies, 0.50),
            "latency_ms_p95": percentile(latencies, 0.95),
            "tokens_per_second_p50": percentile(speeds, 0.50),
            "input_tokens_total": sum(token_in) if token_in else None,
            "output_tokens_total": sum(token_out) if token_out else None,
            "cost_usd_total": total_cost,
            "cost_per_correct_usd": total_cost / passes if passes and total_cost > 0 else None,
            "cost_note": "zero local API cost; excludes electricity and hardware depreciation",
        })

    # Collapse repeats to one majority outcome per task so repeated attempts
    # are not falsely counted as independent tasks in paired comparisons.
    by_model_track_task: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for row in records:
        if row.get("result") in {"PASS", "FAIL"}:
            by_model_track_task[(row.get("model_id", "UNKNOWN"),
                                 row.get("track", "UNKNOWN"),
                                 row.get("task_id", "UNKNOWN"))].append(row)
    model_tracks = sorted({(m, t) for m, t, _ in by_model_track_task})
    paired = []
    for (model_a, track_a), (model_b, track_b) in itertools.combinations(model_tracks, 2):
        if track_a != track_b or model_a == model_b:
            continue
        tasks_a = {task for model, track, task in by_model_track_task
                   if model == model_a and track == track_a}
        tasks_b = {task for model, track, task in by_model_track_task
                   if model == model_b and track == track_b}
        common = sorted(tasks_a & tasks_b)
        a_wins = b_wins = ties = 0
        for task in common:
            a_rows = by_model_track_task[(model_a, track_a, task)]
            b_rows = by_model_track_task[(model_b, track_b, task)]
            a_pass = sum(r["result"] == "PASS" for r in a_rows)
            b_pass = sum(r["result"] == "PASS" for r in b_rows)
            a_fail = sum(r["result"] == "FAIL" for r in a_rows)
            b_fail = sum(r["result"] == "FAIL" for r in b_rows)
            a_outcome, b_outcome = a_pass > a_fail, b_pass > b_fail
            if a_outcome and not b_outcome:
                a_wins += 1
            elif b_outcome and not a_outcome:
                b_wins += 1
            else:
                ties += 1
        paired.append({
            "track": track_a,
            "model_a": model_a,
            "model_b": model_b,
            "paired_tasks": len(common),
            "a_wins": a_wins,
            "b_wins": b_wins,
            "ties": ties,
            "mcnemar_exact_p_unadjusted": exact_mcnemar_p(a_wins, b_wins),
            "method_note": "task-level majority vote; exploratory; no multiple-comparison adjustment",
        })

    return {
        "schema_version": "1.0.0",
        "summary_type": "descriptive_not_model_ranking",
        "groups": summaries,
        "paired_comparisons": paired,
        "limitations": [
            "repeated attempts are correlated; Wilson intervals here are attempt-level descriptive intervals",
            "task-level majority-vote McNemar results are exploratory and unadjusted",
            "only deterministic exact-match results are currently supported",
            "null telemetry is missing data, not zero",
            "local cost excludes electricity, depreciation and operator time",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", required=True)
    parser.add_argument("--output", default="-")
    args = parser.parse_args()
    result = summarize(load_verified_records(args.ledger))
    encoded = json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)
    if args.output == "-":
        print(encoded)
    else:
        Path(args.output).write_text(encoded + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
