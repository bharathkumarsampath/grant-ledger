#!/usr/bin/env python3
"""Check data/grants.json against the rules in CONTRIBUTING.md.

Rules that matter more than the JSON Schema:
  - every reason carries a source_url the funder published
  - a reason typed selection_citation, funder_rationale or purpose_statement
    must be the funder's own words (is_funder_words true)
  - a reason typed none_published carries no text
  - an award with no amount says why in amount_note
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = ["id", "funder", "programme", "recipients", "award", "purpose", "reason", "route", "sources", "last_verified"]
REASON_TYPES = {"selection_citation", "funder_rationale", "purpose_statement", "project_abstract", "none_published"}
FUNDER_WORDS = {"selection_citation", "funder_rationale", "purpose_statement"}
ROUTE_TYPES = {"open_call", "open_nomination", "entry", "nomination", "invitation_only", "none"}
ACTIONABLE = {"open_call", "open_nomination", "entry"}


def check(rec, ids):
    errs = []
    for key in REQUIRED:
        if key not in rec:
            errs.append(f"missing field: {key}")
    if errs:
        return errs
    if not re.fullmatch(r"[a-z0-9-]+", rec["id"]):
        errs.append("id must be lowercase letters, digits and hyphens")
    if rec["id"] in ids:
        errs.append(f"duplicate id: {rec['id']}")
    ids.add(rec["id"])
    if not rec["recipients"]:
        errs.append("recipients is empty")
    for r in rec["recipients"]:
        if not r.get("name"):
            errs.append("recipient without a name")
    reason = rec["reason"]
    rtype = reason.get("type")
    if rtype not in REASON_TYPES:
        errs.append(f"unknown reason.type: {rtype}")
    if not reason.get("source_url", "").startswith("http"):
        errs.append("reason.source_url must be a URL")
    if rtype == "none_published":
        if reason.get("text"):
            errs.append("none_published must not carry reason text")
    else:
        if not reason.get("text"):
            errs.append(f"{rtype} needs reason text")
        if rtype in FUNDER_WORDS and reason.get("is_funder_words") is not True:
            errs.append(f"{rtype} must be flagged as the funder's words")
        if rtype == "project_abstract" and reason.get("is_funder_words") is not False:
            errs.append("project_abstract is the recipient's words: is_funder_words must be false")
    route = rec.get("route") or {}
    rtype_route = route.get("type")
    if rtype_route not in ROUTE_TYPES:
        errs.append(f"unknown route.type: {rtype_route}")
    if not str(route.get("url", "")).startswith("http"):
        errs.append("route.url must be a URL")
    if rtype_route in ACTIONABLE and not (route.get("who") and route.get("how")):
        errs.append(f"{rtype_route} needs who and how: an actionable route is the point")
    if rtype_route not in ACTIONABLE and not (route.get("notes") or route.get("who")):
        errs.append(f"{rtype_route} needs a note saying why there is no application route")
    award = rec["award"]
    if award.get("amount") is None and not award.get("amount_note"):
        errs.append("a null amount needs an amount_note explaining what is missing")
    if award.get("amount") is not None and not isinstance(award["amount"], (int, float)):
        errs.append("amount must be a number or null")
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", rec["last_verified"]):
        errs.append("last_verified must be YYYY-MM-DD")
    if not rec["sources"]:
        errs.append("sources is empty")
    return errs


def main():
    data = json.loads((ROOT / "data" / "grants.json").read_text(encoding="utf-8"))
    ids, problems = set(), 0
    print(f"{'record':52} {'reason type':20} {'amount':>12}")
    print("-" * 88)
    for rec in data:
        errs = check(rec, ids)
        amount = rec.get("award", {}).get("amount")
        shown = f"{amount:,}" if isinstance(amount, (int, float)) else "not published"
        print(f"{rec.get('id','?')[:52]:52} {rec.get('reason',{}).get('type','?'):20} {shown:>12}")
        for e in errs:
            problems += 1
            print(f"  ! {e}")
    print("-" * 88)
    print(f"{len(data)} records, {problems} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
