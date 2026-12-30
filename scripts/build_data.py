#!/usr/bin/env python3
"""Regenerate CSV views from _data/brokers.yaml (the source of truth).

data/brokers.json is a Jekyll template rendered from the same YAML at
site build time, so this script does not touch it.
"""
import collections
import csv
import pathlib
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
brokers = yaml.safe_load((ROOT / "_data/brokers.yaml").read_text())
if not isinstance(brokers, list) or not brokers:
    sys.exit("_data/brokers.yaml: expected a non-empty list")

with open(ROOT / "data/brokers-all.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["broker", "website", "category", "discovered_via", "coverage", "grade",
                "grade_score", "harm_index", "opt_out_method", "email", "form", "phone",
                "mail", "account", "email_scope", "search_visible", "why_not_scored",
                "next_step", "last_verified"])
    for b in brokers:
        o = b.get("opt_out") or {}
        w.writerow([b.get("name", ""), b.get("website", ""), b.get("category", ""),
                    "; ".join(b.get("discovered_via") or []), b.get("coverage", ""),
                    b.get("grade") or "",
                    b["grade_score"] if b.get("grade_score") is not None else "",
                    b["harm_index"] if b.get("harm_index") is not None else "",
                    o.get("method", "unknown"), bool(o.get("email")), bool(o.get("form")),
                    bool(o.get("phone")), bool(o.get("mail")), bool(o.get("account")),
                    o.get("email_scope", "unknown"), b.get("search_visible", "unknown"),
                    b.get("why_not_scored", ""), b.get("next_step", ""),
                    b.get("last_verified", "")])

scored = [b for b in brokers if b.get("coverage") == "scored"]
with open(ROOT / "data/brokers.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["broker", "grade", "grade_score", "harm_index", "no_way_out", "difficulty",
                "breadth", "responsiveness", "persistence", "transparency", "reach",
                "evidence", "website", "discovered_via", "search_visible", "email_scope",
                "last_verified"])
    for b in scored:
        dm = b.get("dimensions") or {}
        o = b.get("opt_out") or {}
        w.writerow([b.get("name", ""), b.get("grade") or "", b.get("grade_score"),
                    b.get("harm_index"), bool(b.get("no_way_out")),
                    dm.get("difficulty"), dm.get("breadth"), dm.get("responsiveness"),
                    dm.get("persistence"), dm.get("transparency"), dm.get("reach"),
                    b.get("evidence", ""), b.get("website", ""),
                    "; ".join(b.get("discovered_via") or []),
                    b.get("search_visible", "unknown"), o.get("email_scope", "unknown"),
                    b.get("last_verified", "")])

print("total", len(brokers), "scored", len(scored))
print("grades", collections.Counter(b["grade"] for b in scored if b.get("grade")))
print("search", collections.Counter(b.get("search_visible", "unknown") for b in brokers))
