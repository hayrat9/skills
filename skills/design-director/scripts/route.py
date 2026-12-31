#!/usr/bin/env python3
"""Structured routing suggestions only: no network, skill execution or project writes."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDITS = {"audit", "full_audit"}

def load_registry():
    return json.loads((ROOT / "references" / "registry.json").read_text(encoding="utf-8"))

def validate(reg):
    names = [s["name"] for s in reg["skills"]]
    assert len(names) == len(set(names)), "duplicate skill"
    assert "design-director" not in names, "recursive director"
    for spec in reg["skills"]:
        assert all(spec.get(k) for k in ["name", "role", "group", "rules", "limitations", "load"])
        assert isinstance(spec["support"], bool)
        for rule in spec["rules"]:
            assert set(rule["objects"]) <= set(reg["objects"])
            assert set(rule.get("modes", reg["modes"])) <= set(reg["modes"])
            assert set(rule.get("needs_any", [])) <= set(reg["needs"])
            assert rule.get("guard") in (None, "hallmark")
            assert isinstance(rule["priority"], int)
    return True

def choose(req, reg=None, available=None):
    reg = reg or load_registry()
    validate(reg)
    result = {"status": "no_match", "lead": None, "supports": [],
              "unavailable": [], "target_mutations": False,
              "write_intent": False, "note": "Suggestion only; read skills and check actual tools."}
    obj, mode = req.get("object"), req.get("mode", "plan")
    if obj not in reg["objects"] or mode not in reg["modes"]:
        result["status"] = "needs_classification"
        return result
    needs = req.get("needs", [])
    if not isinstance(needs, list) or not set(needs) <= set(reg["needs"]):
        result["status"] = "needs_classification"
        return result
    if obj == "backend":
        result["status"] = "out_of_scope"
        return result
    available = set(available) if available is not None else {s["name"] for s in reg["skills"]}
    matches = []
    guarded = set()
    for spec in reg["skills"]:
        priorities = []
        for rule in spec["rules"]:
            if obj not in rule["objects"] or mode not in rule.get("modes", reg["modes"]):
                continue
            wanted = set(rule.get("needs_any", []))
            if wanted and not wanted.intersection(needs):
                if not (mode == "full_audit" and rule.get("full_audit")):
                    continue
            if rule.get("guard") == "hallmark":
                if req.get("identity_locked") or (req.get("existing") and not (
                        mode == "redesign" and req.get("hallmark_redesign_explicit"))):
                    guarded.add(spec["name"])
                    continue
            priorities.append(rule["priority"])
        if priorities:
            if spec["name"] not in available:
                result["unavailable"].append(spec["name"])
            else:
                matches.append((max(priorities), spec))
    matches.sort(key=lambda pair: (-pair[0], pair[1]["name"]))
    explicit = req.get("explicit_skill")
    if explicit in guarded:
        result["status"] = "scope_conflict"
        return result
    if explicit:
        selected = next((s for _, s in matches if s["name"] == explicit), None)
        if selected is None:
            result["status"] = "explicit_skill_unavailable_or_inapplicable"
            return result
    else:
        selected = matches[0][1] if matches else None
    if selected is None:
        return result
    groups = {selected["group"]}
    supports = []
    for _, spec in matches:
        if spec["name"] == selected["name"] or not spec["support"] or spec["group"] in groups:
            continue
        groups.add(spec["group"])
        supports.append(spec["name"])
    result.update(status="selected", lead=selected["name"], supports=supports,
                  write_intent=mode not in AUDITS and mode != "plan",
                  target_mutations=mode not in AUDITS and mode != "plan")
    if mode in AUDITS:
        result["note"] = "Read-only review roles; do not execute generation/mutation steps."
    return result

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 scripts/route.py request.json")
    request = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print(json.dumps(choose(request), ensure_ascii=False, indent=2))
