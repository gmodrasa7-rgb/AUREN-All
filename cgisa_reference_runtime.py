"""Small, deterministic reference interpreter for the AUREN-CGISA v1 subset.

This is a semantic test oracle, not a native-code compiler or optimized runtime.
Only explicitly implemented opcodes are executable. Unknown opcodes fail closed.
"""
from __future__ import annotations

import math
from typing import Any, Iterable


class CGISAError(ValueError):
    """Invalid program, operand, shape, or unsupported operation."""


def _numeric(value: Any, name: str) -> float | int:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise CGISAError(f"{name} must be a numeric scalar")
    if isinstance(value, float) and not math.isfinite(value):
        raise CGISAError(f"{name} must be finite")
    return value


def _matrix(value: Any, name: str) -> list[list[float | int]]:
    if not isinstance(value, (list, tuple)) or not value:
        raise CGISAError(f"{name} must be a non-empty rank-2 matrix")
    rows = []
    width = None
    for row in value:
        if not isinstance(row, (list, tuple)) or not row:
            raise CGISAError(f"{name} must contain non-empty rows")
        if width is None:
            width = len(row)
        if len(row) != width:
            raise CGISAError(f"{name} must be rectangular")
        rows.append([_numeric(x, name) for x in row])
    return rows


def _softmax(values: Any) -> list[float]:
    if not isinstance(values, (list, tuple)) or not values:
        raise CGISAError("SOFTMAX expects a non-empty vector")
    xs = [_numeric(x, "softmax input") for x in values]
    peak = max(xs)
    exps = [math.exp(float(x) - float(peak)) for x in xs]
    total = math.fsum(exps)
    if not math.isfinite(total) or total <= 0:
        raise CGISAError("softmax normalization failed")
    return [x / total for x in exps]


def _matmul(a: Any, b: Any) -> list[list[float | int]]:
    left, right = _matrix(a, "A"), _matrix(b, "B")
    if len(left[0]) != len(right):
        raise CGISAError("MATMUL inner dimensions do not match")
    cols = list(zip(*right))
    return [[math.fsum(float(x) * float(y) for x, y in zip(row, col))
             for col in cols] for row in left]


def verify_compare(candidate: Any, reference: Any, *,
                   abs_tol: float = 0.0, rel_tol: float = 0.0) -> dict[str, Any]:
    for tolerance, name in ((abs_tol, "abs_tol"), (rel_tol, "rel_tol")):
        if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)):
            raise CGISAError(f"{name} must be a finite non-negative number")
        if not math.isfinite(float(tolerance)) or tolerance < 0:
            raise CGISAError(f"{name} must be a finite non-negative number")
    if isinstance(candidate, (int, float)) and not isinstance(candidate, bool):
        c, r = float(candidate), float(_numeric(reference, "reference"))
        delta = abs(c - r)
        passed = delta <= abs_tol + rel_tol * abs(r)
        return {"status": "PASS" if passed else "FAIL", "absolute_error": delta}
    if isinstance(candidate, (list, tuple)) and isinstance(reference, (list, tuple)):
        if len(candidate) != len(reference):
            return {"status": "FAIL", "absolute_error": None}
        results = [verify_compare(c, r, abs_tol=abs_tol, rel_tol=rel_tol)
                   for c, r in zip(candidate, reference)]
        errors = [x["absolute_error"] for x in results if x["absolute_error"] is not None]
        return {"status": "PASS" if all(x["status"] == "PASS" for x in results) else "FAIL",
                "absolute_error": max(errors, default=0.0)}
    return {"status": "PASS" if candidate == reference else "FAIL",
            "absolute_error": 0.0 if candidate == reference else None}


def execute_instruction(opcode: str, args: Iterable[Any], attrs: dict[str, Any] | None = None) -> Any:
    """Execute one supported semantic opcode; never evaluates source strings."""
    values = list(args)
    attrs = attrs or {}
    arity = {"cg.scalar.add": 2, "cg.scalar.sub": 2, "cg.scalar.mul": 2,
             "cg.scalar.div": 2, "cg.tensor.matmul": 2, "cg.tensor.softmax": 1,
             "cg.verify.compare": 2}
    if opcode not in arity:
        raise CGISAError(f"unsupported opcode: {opcode}")
    if len(values) != arity[opcode]:
        raise CGISAError(f"{opcode} expects {arity[opcode]} operands")
    if opcode.startswith("cg.scalar."):
        a, b = (_numeric(v, "operand") for v in values)
        if opcode == "cg.scalar.add":
            return a + b
        if opcode == "cg.scalar.sub":
            return a - b
        if opcode == "cg.scalar.mul":
            return a * b
        if b == 0:
            raise CGISAError("division by zero")
        return a / b
    if opcode == "cg.tensor.matmul":
        return _matmul(*values)
    if opcode == "cg.tensor.softmax":
        return _softmax(values[0])
    if opcode == "cg.verify.compare":
        return verify_compare(values[0], values[1],
                              abs_tol=float(attrs.get("abs_tol", 0.0)),
                              rel_tol=float(attrs.get("rel_tol", 0.0)))
    raise CGISAError(f"unsupported opcode: {opcode}")


def execute_program(program: dict[str, Any], inputs: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run a straight-line register program with explicit inputs and outputs."""
    if not isinstance(program, dict) or not isinstance(program.get("instructions"), list):
        raise CGISAError("program must contain an instructions list")
    registers = dict(inputs or {})
    for index, ins in enumerate(program["instructions"]):
        if not isinstance(ins, dict):
            raise CGISAError(f"instruction {index} must be an object")
        if "const" in ins:
            if set(ins) != {"const", "out"}:
                raise CGISAError(f"invalid constant instruction at {index}")
            registers[ins["out"]] = ins["const"]
            continue
        if not {"op", "in", "out"} <= set(ins) or set(ins) - {"op", "in", "out", "attrs"}:
            raise CGISAError(f"invalid instruction fields at {index}")
        if not isinstance(ins["in"], list) or not isinstance(ins["out"], str):
            raise CGISAError(f"invalid instruction operands at {index}")
        try:
            args = [registers[name] for name in ins["in"]]
        except (KeyError, TypeError) as exc:
            raise CGISAError(f"undefined input register at instruction {index}") from exc
        registers[ins["out"]] = execute_instruction(ins["op"], args, ins.get("attrs"))
    output_names = program.get("outputs", [])
    if not isinstance(output_names, list):
        raise CGISAError("outputs must be a list")
    missing = [name for name in output_names if name not in registers]
    if missing:
        raise CGISAError(f"undefined output registers: {missing}")
    return {name: registers[name] for name in output_names}
