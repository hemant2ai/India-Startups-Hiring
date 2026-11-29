"""Ingest community-submitted Indian startups (Seed / Series A / YC India / Shark Tank)."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

from sync_india_startups import classify_size_tier
from updater import STARTUPS_CSV, STARTUP_FIELDS, load_csv, write_csv

SECTION_RE = re.compile(r"###\s+(.+?)\s*\n+([\s\S]*?)(?=\n###\s+|\Z)")


def parse_issue_body(body: str) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for heading, value in SECTION_RE.findall(body or ""):
        clean = value.strip()
        if clean and clean != "_No response_":
            parsed[heading.strip()] = clean
    return parsed


def ingest_india_startup(body: str, *, csv_path: Path = STARTUPS_CSV) -> dict[str, str]:
    fields = parse_issue_body(body)
    company = fields.get("Startup Name", "").strip()
    eco = fields.get("Ecosystem", "").strip() or "VC Backed"
    rnd = fields.get("Batch / Funding Round", "").strip() or "Seed"
    vc = fields.get("VC / Shark Backers", "").strip() or "Indian Angel / VC"
    city = fields.get("City Hub", "").strip() or "Bengaluru"
    ts_raw = fields.get("Team Size (approx.)", "").strip()
    ts = int(re.search(r"\d+", ts_raw).group(0)) if re.search(r"\d+", ts_raw) else 0
    one_liner = fields.get("One-Liner", "").strip()
    link = fields.get("Official Careers Link (https://...)", "").strip()

    if not company:
        raise ValueError("Missing Startup Name.")
    if not link.startswith(("http://", "https://")):
        raise ValueError(f"Invalid career URL: {link!r}")

    existing = load_csv(csv_path) if csv_path.exists() else []
    if any(r["Company"].strip().lower() == company.lower() for r in existing):
        raise ValueError(f"Startup {company!r} already exists in India_Startups_Directory.csv.")

    entry = {
        "Company": company,
        "Ecosystem": eco,
        "Batch / Round": rnd,
        "Stage": rnd,
        "VC Backers": vc,
        "Team Size": str(ts) if ts else "N/A",
        "Size Tier": classify_size_tier(ts),
        "City Hub": city,
        "Industry": "Indian Tech / D2C",
        "One-Liner": one_liner,
        "ATS Source": "Ashby" if "ashbyhq" in link else ("Greenhouse" if "greenhouse" in link else "Direct Careers"),
        "Open Roles": "0",
        "Website": link,
        "Career Link": link,
    }
    existing.append(entry)
    write_csv(csv_path, STARTUP_FIELDS, existing)
    return entry


def main() -> int:
    body = os.environ.get("ISSUE_BODY", "")
    if not body and len(sys.argv) > 1:
        body = Path(sys.argv[1]).read_text(encoding="utf-8")
    added = ingest_india_startup(body)
    print(f"Added Indian startup: {added['Company']} ({added['Ecosystem']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
