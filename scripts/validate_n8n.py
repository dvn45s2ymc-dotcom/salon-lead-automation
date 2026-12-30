#!/usr/bin/env python3
"""Structural validator for the salon-lead-automation n8n workflow export.

Run:  python3 scripts/validate_n8n.py [path/to/workflow.json]

Checks (no n8n instance required):
  1. JSON parses with 0 errors.
  2. Top-level has name, nodes (non-empty), connections, settings, meta.
  3. Every node has id / name / type / typeVersion / position / parameters;
     node ids and names are unique; typeVersion is numeric; position is [x, y].
  4. Every connection source and target is an existing node name;
     connection keys are nodes; branch arrays are well-formed.
  5. Every non-trigger node is reachable from a trigger (no orphans).
  6. Zero references to Cal.com / Cal.diy (banned for this product line).

Exit code 0 = all checks passed, 1 = at least one failure.
This validates structure and schema only. Importing into a live n8n UI and
executing the workflow was NOT tested here.
"""
import json
import re
import sys
from collections import deque

DEFAULT_PATH = "workflow/salon-lead-automation.json"
TRIGGER_SUFFIXES = ("webhook", "scheduleTrigger", "trigger", "cron", "manualTrigger")


def main(path: str) -> int:
    errors: list[str] = []
    checks: list[tuple[str, bool, str]] = []

    # 1. JSON parse -----------------------------------------------------------
    try:
        with open(path, "r", encoding="utf-8") as fh:
            raw = fh.read()
        data = json.loads(raw)
        checks.append(("JSON parses", True, "0 parse errors"))
    except Exception as exc:  # noqa: BLE001
        print(f"[FAIL] JSON parse error: {exc}")
        return 1

    # 2. Top-level ------------------------------------------------------------
    for key in ("name", "nodes", "connections", "settings", "meta"):
        ok = key in data
        checks.append((f"top-level '{key}' present", ok, "" if ok else "missing"))
        if not ok:
            errors.append(f"missing top-level key: {key}")

    nodes = data.get("nodes")
    connections = data.get("connections")
    if not isinstance(nodes, list) or not nodes:
        errors.append("'nodes' must be a non-empty list")
        nodes = []
    if not isinstance(connections, dict):
        errors.append("'connections' must be an object")
        connections = {}
    if not isinstance(data.get("settings"), dict):
        errors.append("'settings' must be an object")
    if not isinstance(data.get("meta"), dict):
        errors.append("'meta' must be an object")

    # 3. Node schema ----------------------------------------------------------
    required = ("id", "name", "type", "typeVersion", "position", "parameters")
    ids: set[str] = set()
    names: set[str] = set()
    dup_ids: list[str] = []
    dup_names: list[str] = []
    node_types: dict[str, int] = {}

    for i, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"node[{i}] is not an object")
            continue
        for field in required:
            if field not in node:
                errors.append(f"node[{i}] ({node.get('name', '?')}) missing field '{field}'")
        nid = node.get("id")
        if not isinstance(nid, str) or not nid.strip():
            errors.append(f"node[{i}] has invalid id")
        elif nid in ids:
            dup_ids.append(nid)
        else:
            ids.add(nid)
        name = node.get("name")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"node[{i}] has invalid name")
        elif name in names:
            dup_names.append(name)
        else:
            names.add(name)
        if not isinstance(node.get("type"), str) or not node.get("type", "").startswith("n8n-nodes-base."):
            errors.append(f"node {name!r} has unexpected type {node.get('type')!r}")
        if not isinstance(node.get("typeVersion"), (int, float)):
            errors.append(f"node {name!r} typeVersion is not numeric")
        pos = node.get("position")
        if not (isinstance(pos, list) and len(pos) == 2 and all(isinstance(v, (int, float)) for v in pos)):
            errors.append(f"node {name!r} position must be [x, y]")
        if not isinstance(node.get("parameters"), dict):
            errors.append(f"node {name!r} parameters must be an object")
        node_types[node.get("type", "")] = node_types.get(node.get("type", ""), 0) + 1

    checks.append(("node required fields", not any("missing field" in e for e in errors), f"{len(nodes)} nodes checked"))
    checks.append(("unique node ids", not dup_ids, f"duplicates: {dup_ids}" if dup_ids else f"{len(ids)} unique ids"))
    checks.append(("unique node names", not dup_names, f"duplicates: {dup_names}" if dup_names else f"{len(names)} unique names"))
    if dup_ids:
        errors.append(f"duplicate node ids: {dup_ids}")
    if dup_names:
        errors.append(f"duplicate node names: {dup_names}")

    # 4. Connections ----------------------------------------------------------
    bad_sources: list[str] = []
    bad_targets: list[str] = []
    edge_targets: dict[str, list[str]] = {}
    for src, branches in connections.items():
        if src not in names:
            bad_sources.append(src)
            continue
        if not isinstance(branches, dict) or "main" not in branches:
            errors.append(f"connection for {src!r} has no 'main' branch list")
            continue
        main = branches["main"]
        if not isinstance(main, list):
            errors.append(f"connection for {src!r}: 'main' must be a list")
            continue
        for branch in main:
            if not isinstance(branch, list):
                errors.append(f"connection for {src!r}: branch must be a list")
                continue
            for edge in branch:
                if not isinstance(edge, dict) or "node" not in edge or "type" not in edge or "index" not in edge:
                    errors.append(f"connection for {src!r}: malformed edge {edge!r}")
                    continue
                tgt = edge["node"]
                if tgt not in names:
                    bad_targets.append(f"{src} -> {tgt}")
                else:
                    edge_targets.setdefault(src, []).append(tgt)
    if bad_sources:
        errors.append(f"connection sources not found in nodes: {bad_sources}")
    if bad_targets:
        errors.append(f"connection targets not found in nodes: {bad_targets}")
    total_edges = sum(len(v) for v in edge_targets.values())
    checks.append(("connection sources exist", not bad_sources, f"bad: {bad_sources}" if bad_sources else f"{len(connections)} sources"))
    checks.append(("connection targets exist", not bad_targets, f"bad: {bad_targets}" if bad_targets else f"{total_edges} edges"))

    # 5. Reachability from triggers --------------------------------------------
    trigger_names = [
        n["name"] for n in nodes
        if isinstance(n, dict) and isinstance(n.get("type"), str)
        and any(n["type"].endswith(sfx) for sfx in TRIGGER_SUFFIXES)
    ]
    seen: set[str] = set()
    queue: deque[str] = deque()
    for tn in trigger_names:
        if tn not in seen:
            seen.add(tn)
            queue.append(tn)
    while queue:
        cur = queue.popleft()
        for nxt in edge_targets.get(cur, []):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    orphans = sorted(names - seen)
    checks.append(("trigger nodes found", bool(trigger_names), f"{len(trigger_names)} triggers: {trigger_names}"))
    checks.append(("all nodes reachable from a trigger", not orphans, f"orphans: {orphans}" if orphans else f"{len(seen)}/{len(names)} reachable"))
    if not trigger_names:
        errors.append("no trigger node found")
    if orphans:
        errors.append(f"orphan nodes not reachable from a trigger: {orphans}")

    # 6. Cal.com / Cal.diy ban -------------------------------------------------
    banned = re.compile(r"(cal\.com|caldiy|cal\.diy)", re.IGNORECASE)
    hits = sorted({m.group(0) for m in banned.finditer(raw)})
    checks.append(("Cal.com / Cal.diy references = 0", not hits, f"hits: {hits}" if hits else "0 hits"))
    if hits:
        errors.append(f"banned Cal.com/Cal.diy reference found: {hits}")

    # ---- Report -------------------------------------------------------------
    print("n8n workflow structural validation")
    print(f"file: {path}")
    print(f"workflow name: {data.get('name')!r}")
    print(f"nodes: {len(nodes)} | connections: {len(connections)} | edges: {total_edges} | triggers: {len(trigger_names)}")
    print("node types:")
    for t, c in sorted(node_types.items()):
        print(f"  - {t} x{c}")
    print("-" * 60)
    for label, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f" — {detail}" if detail else ""))
    print("-" * 60)
    if errors:
        print(f"RESULT: FAIL ({len(errors)} error(s))")
        for e in errors:
            print("  *", e)
        return 1
    print(f"RESULT: PASS — {len(checks)}/{len(checks)} checks passed, 0 JSON errors, 0 Cal.com references")
    print("NOTE: structural/schema validation only. Import into a live n8n instance was NOT tested.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PATH))
