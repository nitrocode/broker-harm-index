#!/usr/bin/env python3
"""Build data/brokers.json from CSVs and discovery-origin files.
JSON is the source of truth after this build. CSVs are generated views.
NOTE: one-time migration script. It read the old CSV format. Edit brokers.json directly now."""
import csv, json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = pathlib.Path.home() / "workspace/data-broker-removal"

def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())
def domain(s):
    s = re.sub(r"^https?://(www\.)?", "", (s or "").lower()).split("/")[0]
    return s

origins = {}  # norm name or domain -> set
def add_origin(key, label):
    if key: origins.setdefault(key, set()).add(label)

union = SRC / "missing_brokers_union.csv"
if union.exists():
    for r in csv.DictReader(open(union)):
        labels = {"optery": "Optery list", "cvs0_v4": "cvs0 list", "badbool": "BADBOOL list"}
        for s in r["sources"].split(";"):
            lab = labels.get(s.strip())
            if lab:
                add_origin(norm(r["name"]), lab); add_origin(domain(r["website"]), lab)
for fname, lab, namecol, domcol in [
    ("persprotect-missing.csv", "PersProtect list", "name", "domain"),
    ("bazzell-simpleoptout-gaps.csv", "Bazzell / SimpleOptOut list", "name", "website"),
    ("cvs0-177-passers.csv", "cvs0 list", "name", "homepage"),
]:
    p = SRC / fname
    if p.exists():
        for r in csv.DictReader(open(p)):
            add_origin(norm(r[namecol]), lab); add_origin(domain(r[domcol]), lab)

scored = {r["broker"]: r for r in csv.DictReader(open(ROOT / "data/brokers.csv"))}
allrows = list(csv.DictReader(open(ROOT / "data/brokers-all.csv")))
names = {r["broker"] for r in allrows}
# Fix: FamilyTreeNow scored but missing from registry table
if "FamilyTreeNow" not in names:
    s = scored["FamilyTreeNow"]
    allrows.append({"broker": "FamilyTreeNow", "website": "familytreenow.com",
        "category": "people-search", "privacy_email": "", "has_email": "FALSE",
        "has_form": "TRUE", "difficulty": "", "method": "form", "status": "in registry",
        "coverage": "scored", "source_url": s["source_url"], "last_verified": s["last_verified"]})

SEARCH_YES = {"UnMask","Whitepages","Information.com","Spokeo","BeenVerified","Peoplefinders",
  "FastPeopleSearch","TruePeopleSearch.com","FamilyTreeNow","CheckPeople","NICTUSA","MyLife",
  "Intelius","Instant Checkmate","CourtRecords.us","Private Records","Social Catfish","ZoomInfo"}
SEARCH_NO = {"LicenseData", "ArrestFacts"}
DIMS = [("difficulty","difficulty_30"),("breadth","breadth_20"),("responsiveness","responsiveness_15"),
        ("persistence","persistence_15"),("transparency","transparency_10"),("reach","reach_10")]

def grade(gs):
    return "A" if gs>=90 else "B" if gs>=80 else "C" if gs>=70 else "D" if gs>=60 else "F"

brokers = []
for r in allrows:
    name = r["broker"]
    ALIAS = {"Acxiom LLC":"Acxiom","CHECKPEOPLE":"CheckPeople","FastPeopleSearch.io":"FastPeopleSearch",
      "INFORMATION.COM":"Information.com","Instant Checkmate LLC":"Instant Checkmate",
      "Private Records LLC":"Private Records","StateRecords.org network":"CourtRecords.us",
      "UNMASK":"UnMask","ZoomInfo Technologies":"ZoomInfo"}
    s = scored.get(ALIAS.get(name, name))
    # variant match for scored coverage
    is_scored = s is not None or r["coverage"] == "scored"
    via = sorted(origins.get(norm(name), set()) | origins.get(domain(r["website"]), set()))
    if s: via = ["Manual opt-out run (priority list)"] + [v for v in via]
    if not via: via = ["Registry import - origin not recorded"]
    method = (r["method"] or "").strip()
    ml = method.lower()
    has_email = r["has_email"] == "TRUE" or "email" in ml or bool(r["privacy_email"])
    has_form = r["has_form"] == "TRUE" or "form" in ml or "portal" in ml
    b = {
        "name": ALIAS.get(name, name),
        "aliases": [name] if name in ALIAS else [],
        "website": r["website"] or (domain(s["source_url"]) if s else ""),
        "category": r["category"] or "unknown",
        "discovered_via": via,
        "coverage": "scored" if is_scored else "not yet tested",
        "status": r["status"],
        "opt_out": {
            "method": method or "unknown",
            "email": has_email, "form": has_form,
            "phone": "phone" in ml or "call" in ml,
            "mail": "mail" in ml and "email" not in ml,
            "account": "account" in ml or "trial" in ml or "signup" in ml,
            "other": bool(method) and not (has_email or has_form),
            "privacy_email": r["privacy_email"],
            "email_scope": "unique email per opt-out" if name == "BeenVerified" else "unknown",
        },
        "search_visible": "yes" if ALIAS.get(name,name) in SEARCH_YES else "no" if ALIAS.get(name,name) in SEARCH_NO else "unknown",
        "grade_score": None, "grade": None, "harm_index": None,
        "no_way_out": False, "dimensions": None, "evidence": "",
        "last_verified": r["last_verified"] or (s["last_verified"] if s else ""),
        "why_not_scored": "", "next_step": "",
    }
    if name == "BeenVerified":
        b["evidence_note"] = "Plus alias rejected as task-specific. Dot variant accepted Dec 18, 2026."
    if s:
        harm = int(s["harm_index_0_100"]); gs = 100 - harm
        b.update({"grade_score": gs, "grade": grade(gs), "harm_index": harm,
            "no_way_out": s["no_way_out"] == "yes", "evidence": s["evidence"],
            "last_verified": s["last_verified"],
            "dimensions": {k: (int(s[c]) if s[c] else None) for k, c in DIMS}})
        b["next_step"] = "Recheck listing and route each quarter."
    else:
        # Derived reason. Not verified per broker.
        web = domain(r["website"])
        if r["status"] == "looked_at":
            why, nxt = "Checked once. Route unclear or site unreadable.", "Recheck route, then pilot."
        elif web and not re.search(r"\.(com|net|org|us|io|co|gov)$", web):
            why, nxt = "Likely non-US broker. Low priority for US family.", "Confirm US data, then pilot."
        elif not has_email and not has_form:
            why, nxt = "No email or form route on file.", "Find a route, then pilot."
        elif "b2b" in (r["category"] or "").lower() or "marketing" in (r["category"] or "").lower():
            why, nxt = "B2B or marketing data. Lower exposure risk.", "Pilot after people-search brokers."
        else:
            why, nxt = "Route on file. Not tested yet. Time and priority.", "Pilot one person, then roll out."
        b["why_not_scored"] = why + " (derived, not verified)"
        b["next_step"] = nxt
    brokers.append(b)

brokers.sort(key=lambda b: (b["grade_score"] is None, b["grade_score"] if b["grade_score"] is not None else 999, b["name"].lower()))
out = {"updated": "2026-12-18", "count": len(brokers),
       "scored_count": sum(1 for b in brokers if b["coverage"] == "scored"),
       "brokers": brokers}
(ROOT / "data/brokers.json").write_text(json.dumps(out, indent=1) + "\n")

# Regenerated CSV views
with open(ROOT / "data/brokers-all.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["broker","website","category","discovered_via","coverage","grade","grade_score",
                "harm_index","opt_out_method","email","form","phone","mail","account",
                "email_scope","search_visible","why_not_scored","next_step","last_verified"])
    for b in brokers:
        o = b["opt_out"]
        w.writerow([b["name"], b["website"], b["category"], "; ".join(b["discovered_via"]),
            b["coverage"], b["grade"] or "", b["grade_score"] if b["grade_score"] is not None else "",
            b["harm_index"] if b["harm_index"] is not None else "", o["method"],
            o["email"], o["form"], o["phone"], o["mail"], o["account"], o["email_scope"],
            b["search_visible"], b["why_not_scored"], b["next_step"], b["last_verified"]])
print("total", len(brokers), "scored", out["scored_count"])
import collections
print("via", collections.Counter(v for b in brokers for v in b["discovered_via"]))
print("grades", collections.Counter(b["grade"] for b in brokers if b["grade"]))
print("search", collections.Counter(b["search_visible"] for b in brokers))

with open(ROOT / "data/brokers.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["broker","grade","grade_score","harm_index","no_way_out","difficulty","breadth",
                "responsiveness","persistence","transparency","reach","evidence","website",
                "discovered_via","search_visible","email_scope","last_verified"])
    for b in brokers:
        if b["coverage"] != "scored": continue
        dm = b["dimensions"] or {}
        w.writerow([b["name"], b["grade"], b["grade_score"], b["harm_index"], b["no_way_out"],
            dm.get("difficulty"), dm.get("breadth"), dm.get("responsiveness"), dm.get("persistence"),
            dm.get("transparency"), dm.get("reach"), b["evidence"], b["website"],
            "; ".join(b["discovered_via"]), b["search_visible"], b["opt_out"]["email_scope"],
            b["last_verified"]])
