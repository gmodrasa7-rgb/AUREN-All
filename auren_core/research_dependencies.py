"""Dependency graph checks and invalidation propagation for research records."""
from __future__ import annotations
from collections import deque
from typing import Any, Iterable

def validate_dependency_graph(records: Iterable[dict[str, Any]]) -> list[str]:
    items = list(records)
    by_id: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for record in items:
        rid = record.get("record_id")
        if not isinstance(rid, str) or not rid:
            errors.append("record has missing or invalid record_id")
            continue
        if rid in by_id:
            errors.append(f"duplicate record_id: {rid}")
        by_id[rid] = record
    adjacency: dict[str, list[str]] = {rid: [] for rid in by_id}
    for rid, record in by_id.items():
        deps = record.get("dependencies", [])
        if not isinstance(deps, list):
            errors.append(f"{rid}: dependencies must be a list")
            continue
        for dep in deps:
            if not isinstance(dep, str) or dep not in by_id:
                errors.append(f"{rid}: missing dependency: {dep!r}")
            elif dep == rid:
                errors.append(f"{rid}: self-dependency")
            else:
                adjacency[rid].append(dep)
    # Three-colour DFS detects cycles; edge direction is record -> prerequisite.
    colour: dict[str, int] = {rid: 0 for rid in by_id}
    stack: list[str] = []
    reported: set[tuple[str, ...]] = set()
    def visit(node: str) -> None:
        colour[node] = 1
        stack.append(node)
        for dep in adjacency[node]:
            if colour[dep] == 0:
                visit(dep)
            elif colour[dep] == 1:
                start = stack.index(dep)
                cycle = tuple(stack[start:] + [dep])
                if cycle not in reported:
                    reported.add(cycle)
                    errors.append("dependency cycle: " + " -> ".join(cycle))
        stack.pop()
        colour[node] = 2
    for rid in by_id:
        if colour[rid] == 0:
            visit(rid)
    return errors

def affected_descendants(seed_ids: Iterable[str], records: Iterable[dict[str, Any]]) -> list[str]:
    """Return transitive dependants of changed records, excluding the seeds."""
    reverse: dict[str, set[str]] = {}
    for record in records:
        rid = record.get("record_id")
        deps = record.get("dependencies", [])
        if not isinstance(rid, str) or not isinstance(deps, list):
            continue
        for dep in deps:
            if isinstance(dep, str):
                reverse.setdefault(dep, set()).add(rid)
    seeds = set(seed_ids)
    seen = set(seeds)
    queue = deque(sorted(seeds))
    affected: set[str] = set()
    while queue:
        current = queue.popleft()
        for child in sorted(reverse.get(current, set())):
            if child not in seen:
                seen.add(child)
                affected.add(child)
                queue.append(child)
    return sorted(affected)
