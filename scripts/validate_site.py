#!/usr/bin/env python3
"""Validate registry, generated views, and index.md JS contract.

Catches the Dec 2026 bug class: data/brokers.json renders a top-level
array, but index JS expected an object. Also checks counts in prose,
grade math, duplicate names, required fields, local links, and PII.
"""
import csv
import pathlib
import re
import sys

try:
    import yaml
except ImportError:
    sys.exit("PyYAML required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def check(cond, msg):
    if not cond:
        errors.append(msg)


brokers = yaml.safe_load((ROOT / "_data/brokers.yaml").read_text())
check(isinstance(brokers, list) and bool(brokers), "_data/brokers.yaml must be a non-empty list")
if not isinstance(brokers, list):
    sys.exit("\n".join(errors))

# JSON contract: template must render the YAML list itself (array),
# and index JS must handle that array explicitly.
tmpl = (ROOT / "data/brokers.json").read_text()
check("site.data.brokers | jsonify" in tmpl,
      "data/brokers.json must jsonify site.data.brokers (top-level array)")
index = (ROOT / "index.md").read_text()
check("Array.isArray(d)" in index,
      "index.md JS must handle top-level array JSON (Array.isArray(d))")
check('fetch("data/brokers.json")' in index, "index.md must fetch data/brokers.json")
for el in ("cards", "q", "cov", "sv", "all-body", "count", "pager", "pager2"):
    check(f'id="{el}"' in index, f"index.md missing element id={el} used by JS")
    check(f'getElementById("{el}")' in index, f"index.md JS missing getElementById({el})")

# Fields the JS dereferences without guards.
required = ["name", "website", "category", "discovered_via", "coverage",
            "opt_out", "search_visible", "why_not_scored", "next_step"]
opt_required = ["method", "email", "form", "phone", "mail", "account", "email_scope"]
dims = ["difficulty", "breadth", "responsiveness", "persistence", "transparency", "reach"]
names = set()
scored = []
for b in brokers:
    name = b.get("name", "?")
    check(name.lower() not in names, f"duplicate broker name: {name}")
    names.add(name.lower())
    for f in required:
        check(f in b, f"{name}: missing field {f}")
    check(isinstance(b.get("discovered_via"), list), f"{name}: discovered_via must be a list")
    o = b.get("opt_out") or {}
    for f in opt_required:
        check(f in o, f"{name}: opt_out missing {f}")
    check(b.get("search_visible") in ("yes", "no", "unknown"),
          f"{name}: bad search_visible {b.get('search_visible')!r}")
    if b.get("coverage") == "scored":
        scored.append(b)
        for f in ("grade", "grade_score", "harm_index", "dimensions", "evidence", "last_verified"):
            check(b.get(f) not in (None, ""), f"{name}: scored but missing {f}")
        gs, hi = b.get("grade_score"), b.get("harm_index")
        if isinstance(gs, (int, float)) and isinstance(hi, (int, float)):
            check(abs(gs + hi - 100) < 0.51, f"{name}: grade_score + harm_index != 100")
            want = "A" if gs >= 90 else "B" if gs >= 80 else "C" if gs >= 70 else "D" if gs >= 60 else "F"
            check(b.get("grade") == want, f"{name}: grade {b.get('grade')} != {want} for {gs}")
        d = b.get("dimensions") or {}
        for dim in dims:
            v = d.get(dim)
            check(v is None or (isinstance(v, (int, float)) and 0 <= v <= 10),
                  f"{name}: dimension {dim}={v!r} out of 0..10/null")
    else:
        check(bool(b.get("why_not_scored") or b.get("next_step")),
              f"{name}: unscored needs why_not_scored or next_step")

total, n_scored = len(brokers), len(scored)
avg = round(sum(b["grade_score"] for b in scored) / n_scored, 1) if n_scored else 0

# Counts stated in prose must match data.
for fname in ("index.md", "README.md", "methodology.md", "testimony-one-pager.md"):
    text = (ROOT / fname).read_text()
    for m in re.finditer(r"([\d,]+) brokers", text):
        check(int(m.group(1).replace(",", "")) in (total, n_scored),
              f"{fname}: '{m.group(0)}' matches neither total {total} nor scored {n_scored}")
    for m in re.finditer(r"other ([\d,]+)", text):
        check(int(m.group(1).replace(",", "")) == total - n_scored,
              f"{fname}: 'other {m.group(1)}' != unscored {total - n_scored}")
    for m in re.finditer(r"[Aa]verage grade score is ([\d]+(?:\.[\d]+)?)", text):
        check(float(m.group(1)) == avg, f"{fname}: average {m.group(1)} != {avg}")

# Generated CSV views must match YAML row counts.
for fname, want in (("data/brokers-all.csv", total), ("data/brokers.csv", n_scored)):
    rows = list(csv.reader(open(ROOT / fname)))
    check(len(rows) - 1 == want, f"{fname}: {len(rows)-1} data rows != {want}")

# Local markdown links must resolve.
for md in ROOT.glob("*.md"):
    for target in re.findall(r"\]\(([^)#\s]+)\)", md.read_text()):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        check((ROOT / target).exists(), f"{md.name}: broken local link {target}")

# No family PII in public data/pages (LICENSE copyright holder exempt).
pii = re.compile(r"\b(Perrault|Klabunde|Bhatia|Amanda|Lyla|Millie)\b|"
                 r"[\w.+-]+@(duck\.com|owasp\.org)|"
                 r"\b\d{3}[- ]\d{3}[- ]\d{4}\b")
for path in list(ROOT.glob("*.md")) + [ROOT / "_data/brokers.yaml"]:
    for i, line in enumerate(path.read_text().splitlines(), 1):
        check(not pii.search(line), f"PII pattern {path.name}:{i}: {line.strip()[:80]}")

if errors:
    print("FAIL", len(errors))
    print("\n".join(errors[:50]))
    sys.exit(1)
print(f"OK total={total} scored={n_scored} avg={avg}")
