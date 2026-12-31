"""Reproducible correctness-gated microbenchmark harness for CGISA.

Measures steady-state host-call latency only. It does not claim device energy,
cold-start, native CPU/GPU/NPU performance, or cross-device comparability.
"""
from __future__ import annotations

import hashlib
import json
import platform
import statistics
import sys
import time
from typing import Any, Callable

from cgisa_reference_runtime import CGISAError, verify_compare


def _canonical_hash(value: Any) -> str:
    try:
        raw = json.dumps(value, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise CGISAError(f"benchmark output is not strict JSON: {exc}") from exc
    return hashlib.sha256(raw).hexdigest()


def _percentile(values: list[float], percentile: float) -> float:
    if not values:
        raise CGISAError("percentile requires samples")
    if not 0.0 <= percentile <= 100.0:
        raise CGISAError("percentile must be in 0..100")
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1,
                       int((percentile / 100.0) * len(ordered) + 0.999999) - 1))
    return ordered[index]


def run_benchmark(cases: dict[str, Callable[[], Any]], expected: Any, *,
                  warmups: int = 50, iterations: int = 500,
                  abs_tol: float = 0.0, rel_tol: float = 0.0,
                  target_profile: str = "unspecified") -> dict[str, Any]:
    """Run correctness-gated, interleaved steady-state timing for named callables."""
    if not isinstance(cases, dict) or not cases or any(
        not isinstance(name, str) or not name or not callable(fn)
        for name, fn in cases.items()
    ):
        raise CGISAError("cases must map non-empty names to callables")
    if isinstance(warmups, bool) or not isinstance(warmups, int) or not 0 <= warmups <= 100000:
        raise CGISAError("warmups must be an integer in 0..100000")
    if isinstance(iterations, bool) or not isinstance(iterations, int) or not 10 <= iterations <= 1000000:
        raise CGISAError("iterations must be an integer in 10..1000000")
    if not isinstance(target_profile, str) or not target_profile:
        raise CGISAError("target_profile must be a non-empty string")

    names = sorted(cases)
    for name in names:
        for _ in range(warmups):
            output = cases[name]()
            verdict = verify_compare(output, expected, abs_tol=abs_tol, rel_tol=rel_tol)
            if verdict["status"] != "PASS":
                raise CGISAError(f"warmup correctness failure for {name}")

    samples: dict[str, list[float]] = {name: [] for name in names}
    output_hashes: dict[str, str] = {}
    for iteration in range(iterations):
        # Rotate start order to reduce systematic first/last-case bias.
        offset = iteration % len(names)
        order = names[offset:] + names[:offset]
        for name in order:
            start = time.perf_counter_ns()
            output = cases[name]()
            elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000.0
            verdict = verify_compare(output, expected, abs_tol=abs_tol, rel_tol=rel_tol)
            if verdict["status"] != "PASS":
                raise CGISAError(f"measured correctness failure for {name}")
            samples[name].append(elapsed_ms)
            output_hashes[name] = _canonical_hash(output)

    results = {}
    for name in names:
        values = samples[name]
        results[name] = {
            "samples": len(values),
            "median_ms": statistics.median(values),
            "p95_ms": _percentile(values, 95.0),
            "mean_ms": statistics.fmean(values),
            "min_ms": min(values),
            "max_ms": max(values),
            "output_sha256": output_hashes[name],
            "correctness": "PASS",
        }
    return {
        "schema_version": 1,
        "measurement": "steady_state_host_call_latency",
        "target_profile": target_profile,
        "warmups_per_case": warmups,
        "iterations_per_case": iterations,
        "environment": {
            "python": sys.version.split()[0],
            "implementation": platform.python_implementation(),
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "processor": platform.processor() or "unknown",
        },
        "results": results,
        "limitations": [
            "not a cold-start measurement",
            "not an energy or power measurement",
            "not a native CPU/GPU/NPU benchmark unless the supplied callables use those backends",
            "compare only runs with equivalent semantics, dtype, shape, accuracy tolerance and target conditions",
        ],
    }
