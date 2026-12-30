"""Small, dependency-free graph checks for UOET supply-chain research.

Evidence modes are deliberately isolated:
- observed: only OBSERVED_PUBLIC edges are traversed
- synthetic: only SYNTHETIC edges are traversed

UNKNOWN edges are never traversed. Synthetic test success is not evidence
about a real supplier network.
"""
from collections import deque


_ALLOWED = {
    "observed": {"OBSERVED_PUBLIC"},
    "synthetic": {"SYNTHETIC"},
}


def _validate(nodes, edges, mode):
    if mode not in _ALLOWED:
        raise ValueError("mode must be 'observed' or 'synthetic'")
    node_ids = set(nodes)
    if len(node_ids) != len(nodes):
        raise ValueError("node identifiers must be unique")
    for edge in edges:
        if edge.get("source") not in node_ids or edge.get("target") not in node_ids:
            raise ValueError("edge endpoint is not declared")
        if edge.get("status") not in {"OBSERVED_PUBLIC", "SYNTHETIC", "UNKNOWN"}:
            raise ValueError("unsupported evidence status")


def reachable(nodes, edges, sources, targets, *, mode, removed=()):
    """Return target IDs reachable from sources under one evidence mode."""
    _validate(nodes, edges, mode)
    node_ids = set(nodes)
    removed = set(removed)
    if not set(sources) <= node_ids or not set(targets) <= node_ids:
        raise ValueError("source or target is not declared")
    if removed & (set(sources) | set(targets)):
        raise ValueError("do not remove declared source or target nodes")

    adjacency = {node: [] for node in node_ids if node not in removed}
    for edge in edges:
        if edge["status"] in _ALLOWED[mode]:
            src, dst = edge["source"], edge["target"]
            if src not in removed and dst not in removed:
                adjacency[src].append(dst)

    seen = {node for node in sources if node not in removed}
    queue = deque(seen)
    while queue:
        current = queue.popleft()
        for nxt in adjacency.get(current, ()):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen & set(targets)


def all_targets_reachable(nodes, edges, sources, targets, *, mode, removed=()):
    """True only when every requested target remains reachable."""
    targets = set(targets)
    return reachable(
        nodes, edges, sources, targets, mode=mode, removed=removed
    ) == targets


def single_node_cut_candidates(nodes, edges, sources, targets, *, mode):
    """Find internal nodes whose removal disconnects at least one target.

    Returns candidates for investigation, not a probabilistic risk ranking.
    """
    _validate(nodes, edges, mode)
    targets = set(targets)
    if not all_targets_reachable(nodes, edges, sources, targets, mode=mode):
        return []
    protected = set(sources) | targets
    candidates = []
    for node in nodes:
        if node in protected:
            continue
        if not all_targets_reachable(
            nodes, edges, sources, targets, mode=mode, removed={node}
        ):
            candidates.append(node)
    return candidates
