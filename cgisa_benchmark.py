"""Reproducible correctness-gated microbenchmark harness for CGISA.

Measures steady-state host-call latency only. It does not claim device energy,
cold-start, native CPU/GPU/NPU performance, or cross-device comparability.
"""
from __future__ import annotations

import hashlib
import json
import math
import platform
import random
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
                  target_profile: str = "unspecified",
                  sessions: int = 5, interleaving: str = "random",
                  random_seed: int = 0) -> dict[str, Any]:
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
    if isinstance(sessions, bool) or not isinstance(sessions, int) or not 1 <= sessions <= 100:
        raise CGISAError("sessions must be an integer in 1..100")
    if interleaving not in {"rotate", "random"}:
        raise CGISAError("interleaving must be 'rotate' or 'random'")
    if isinstance(random_seed, bool) or not isinstance(random_seed, int):
        raise CGISAError("random_seed must be an integer")

    names = sorted(cases)
    for name in names:
        for _ in range(warmups):
            output = cases[name]()
            verdict = verify_compare(output, expected, abs_tol=abs_tol, rel_tol=rel_tol)
            if verdict["status"] != "PASS":
                raise CGISAError(f"warmup correctness failure for {name}")

    samples: dict[str, list[float]] = {name: [] for name in names}
    session_means: dict[str, list[float]] = {name: [] for name in names}
    output_hashes: dict[str, str] = {}
    order_hashes: list[str] = []
    rng = random.Random(random_seed)
    for session in range(sessions):
        session_samples: dict[str, list[float]] = {name: [] for name in names}
        for iteration in range(iterations):
            if interleaving == "random":
                order = names.copy()
                rng.shuffle(order)
            else:
                offset = iteration % len(names)
                order = names[offset:] + names[:offset]
            order_hashes.append(_canonical_hash(order))
            for name in order:
                start = time.perf_counter_ns()
                output = cases[name]()
                elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000.0
                verdict = verify_compare(output, expected, abs_tol=abs_tol, rel_tol=rel_tol)
                if verdict["status"] != "PASS":
                    raise CGISAError(f"measured correctness failure for {name}")
                samples[name].append(elapsed_ms)
                session_samples[name].append(elapsed_ms)
                output_hashes[name] = _canonical_hash(output)
        for name in names:
            session_means[name].append(statistics.fmean(session_samples[name]))

    results = {}
    for name in names:
        values = samples[name]
        means = session_means[name]
        between_session_sd = statistics.stdev(means) if len(means) > 1 else 0.0
        mean_of_sessions = statistics.fmean(means)
        standard_error = between_session_sd / math.sqrt(len(means)) if len(means) > 1 else 0.0
        results[name] = {
            "samples": len(values),
            "median_ms": statistics.median(values),
            "p95_ms": _percentile(values, 95.0),
            "mean_ms": statistics.fmean(values),
            "min_ms": min(values),
            "max_ms": max(values),
            "session_means_ms": means,
            "between_session_mean_ms": mean_of_sessions,
            "between_session_stddev_ms": between_session_sd,
            "between_session_cv": (between_session_sd / mean_of_sessions) if mean_of_sessions else 0.0,
            "between_session_mean_ci95_approx_ms": [
                mean_of_sessions - 1.96 * standard_error,
                mean_of_sessions + 1.96 * standard_error
            ],
            "output_sha256": output_hashes[name],
            "correctness": "PASS",
        }
    return {
        "schema_version": 1,
        "measurement": "steady_state_host_call_latency",
        "target_profile": target_profile,
        "warmups_per_case": warmups,
        "iterations_per_case_per_session": iterations,
        "sessions": sessions,
        "interleaving": interleaving,
        "random_seed": random_seed,
        "execution_order_sha256": _canonical_hash(order_hashes),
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
