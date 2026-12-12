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
    all_integer = all(isinstance(x, int) and not isinstance(x, bool)
                      for matrix in (left, right) for row in matrix for x in row)
    if all_integer:
        return [[sum(x * y for x, y in zip(row, col))
                 for col in cols] for row in left]
    return [[math.fsum(float(x) * float(y) for x, y in zip(row, col))
             for col in cols] for row in left]


def _typed_equal(candidate: Any, reference: Any) -> bool:
    if isinstance(candidate, bool) != isinstance(reference, bool):
        return False
    if isinstance(candidate, (int, float)) and not isinstance(candidate, bool):
        if not isinstance(reference, (int, float)) or isinstance(reference, bool):
            return False
        return type(candidate) is type(reference) and candidate == reference
    if isinstance(candidate, (list, tuple)) and isinstance(reference, (list, tuple)):
        return (type(candidate) is type(reference) and len(candidate) == len(reference)
                and all(_typed_equal(a, b) for a, b in zip(candidate, reference)))
    if isinstance(candidate, dict) and isinstance(reference, dict):
        return (candidate.keys() == reference.keys()
                and all(_typed_equal(candidate[k], reference[k]) for k in candidate))
    return type(candidate) is type(reference) and candidate == reference


def verify_compare(candidate: Any, reference: Any, *,
                   abs_tol: float = 0.0, rel_tol: float = 0.0) -> dict[str, Any]:
    for tolerance, name in ((abs_tol, "abs_tol"), (rel_tol, "rel_tol")):
        if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)):
            raise CGISAError(f"{name} must be a finite non-negative number")
        if not math.isfinite(float(tolerance)) or tolerance < 0:
            raise CGISAError(f"{name} must be a finite non-negative number")
    if isinstance(candidate, bool) or isinstance(reference, bool):
        passed = type(candidate) is type(reference) and candidate == reference
        return {"status": "PASS" if passed else "FAIL", "absolute_error": 0.0 if passed else None}
    if isinstance(candidate, int) and isinstance(reference, int):
        delta = abs(candidate - reference)
        return {"status": "PASS" if delta == 0 else "FAIL", "absolute_error": delta}
    if isinstance(candidate, float) and isinstance(reference, float):
        if not math.isfinite(candidate) or not math.isfinite(reference):
            return {"status": "FAIL", "absolute_error": None}
        delta = abs(candidate - reference)
        passed = delta <= abs_tol + rel_tol * abs(reference)
        return {"status": "PASS" if passed else "FAIL", "absolute_error": delta}
    if isinstance(candidate, (list, tuple)) and isinstance(reference, (list, tuple)):
        if type(candidate) is not type(reference) or len(candidate) != len(reference):
            return {"status": "FAIL", "absolute_error": None}
        results = [verify_compare(c, r, abs_tol=abs_tol, rel_tol=rel_tol)
                   for c, r in zip(candidate, reference)]
        errors = [x["absolute_error"] for x in results if x["absolute_error"] is not None]
        return {"status": "PASS" if all(x["status"] == "PASS" for x in results) else "FAIL",
                "absolute_error": max(errors, default=0.0)}
    passed = _typed_equal(candidate, reference)
    return {"status": "PASS" if passed else "FAIL",
            "absolute_error": 0.0 if passed else None}


def execute_instruction(opcode: str, args: Iterable[Any], attrs: dict[str, Any] | None = None) -> Any:
    values = list(args)
    if attrs is None:
        attrs = {}
    if not isinstance(attrs, dict):
        raise CGISAError("instruction attributes must be an object")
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
                              abs_tol=attrs.get("abs_tol", 0.0),
                              rel_tol=attrs.get("rel_tol", 0.0))
    raise CGISAError(f"unsupported opcode: {opcode}")


def execute_program(program: dict[str, Any], inputs: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run a straight-line SSA program; every register is defined exactly once."""
    if not isinstance(program, dict) or not isinstance(program.get("instructions"), list):
        raise CGISAError("program must contain an instructions list")
    if inputs is None:
        inputs = {}
    if not isinstance(inputs, dict) or any(not isinstance(k, str) or not k for k in inputs):
        raise CGISAError("inputs must map non-empty register names to values")
    registers = dict(inputs)
    defined = set(registers)
    for index, ins in enumerate(program["instructions"]):
        if not isinstance(ins, dict):
            raise CGISAError(f"instruction {index} must be an object")
        if "const" in ins:
            if set(ins) != {"const", "out"}:
                raise CGISAError(f"invalid constant instruction at {index}")
            out = ins["out"]
            if not isinstance(out, str) or not out or out in defined:
                raise CGISAError(f"SSA register redefinition at instruction {index}")
            registers[out] = ins["const"]
            defined.add(out)
            continue
        if not {"op", "in", "out"} <= set(ins) or set(ins) - {"op", "in", "out", "attrs"}:
            raise CGISAError(f"invalid instruction fields at {index}")
        if not isinstance(ins["in"], list) or not isinstance(ins["out"], str) or not ins["out"]:
            raise CGISAError(f"invalid instruction operands at {index}")
        if ins["out"] in defined:
            raise CGISAError(f"SSA register redefinition at instruction {index}")
        if "attrs" in ins and not isinstance(ins["attrs"], dict):
            raise CGISAError(f"instruction attributes must be an object at {index}")
        try:
            args = [registers[name] for name in ins["in"]]
        except (KeyError, TypeError) as exc:
            raise CGISAError(f"undefined input register at instruction {index}") from exc
        registers[ins["out"]] = execute_instruction(ins["op"], args, ins.get("attrs"))
        defined.add(ins["out"])
    output_names = program.get("outputs", [])
    if (not isinstance(output_names, list)
            or any(not isinstance(name, str) or not name for name in output_names)
            or len(output_names) != len(set(output_names))):
        raise CGISAError("outputs must be a unique list of register names")
    missing = [name for name in output_names if name not in registers]
    if missing:
        raise CGISAError(f"undefined output registers: {missing}")
    return {name: registers[name] for name in output_names}
