"""CLI filter for India-Startups-Hiring roles."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from sync_india_startups import is_effective_founding
from updater import JOBS_CSV


def load_jobs(csv_path: Path = JOBS_CSV) -> list[dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def filter_jobs(
    rows: list[dict[str, str]],
    *,
    keyword: str = "",
    city: str = "",
    role_track: str = "",
    ecosystem: str = "",
    remote_only: bool = False,
    founding_builder: bool = False,
    seed_only: bool = False,
    max_team: int = 0,
) -> list[dict[str, str]]:
    out = rows
    if keyword:
        q = keyword.strip().lower()
        out = [r for r in out if any(q in str(v).lower() for v in r.values())]
    if city:
        c = city.strip().lower()
        out = [r for r in out if c in r.get("City Hub", "").lower() or c in r.get("Location", "").lower()]
    if role_track:
        rt = role_track.strip().lower()
        out = [r for r in out if rt in r.get("Role Track", "").lower() or rt in r.get("Role/Title", "").lower()]
    if ecosystem:
        e = ecosystem.strip().lower()
        out = [r for r in out if e in r.get("Ecosystem", "").lower() or e in r.get("VC Backers", "").lower()]
    if remote_only:
        out = [r for r in out if r.get("Work Mode") == "Remote"]
    if founding_builder:
        out = [r for r in out if is_effective_founding(r)]
    if seed_only:
        out = [r for r in out if "Scaleup" not in r.get("Size Tier", "") and "Scaleup" not in r.get("Stage", "")]
    if max_team > 0:
        out = [r for r in out if r.get("Team Size", "").isdigit() and int(r["Team Size"]) <= max_team]
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Filter India Startups Hiring live roles.")
    p.add_argument("-k", "--keyword", default="")
    p.add_argument("--city", default="", help="Bengaluru, Delhi NCR, Mumbai, Hyderabad, Pune, Chennai")
    p.add_argument("--role", default="", help="AI, Systems, Founding, Full-Stack")
    p.add_argument("--ecosystem", default="", help="YC India, Peak XV, Shark Tank, Fintech")
    p.add_argument("--remote", action="store_true")
    p.add_argument("--founding-builder", action="store_true")
    p.add_argument("--seed-only", action="store_true", help="Exclude 100+ employee Scaleups / Unicorns")
    p.add_argument("--max-team", type=int, default=0)
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    res = filter_jobs(
        load_jobs(),
        keyword=args.keyword,
        city=args.city,
        role_track=args.role,
        ecosystem=args.ecosystem,
        remote_only=args.remote,
        founding_builder=args.founding_builder,
        seed_only=args.seed_only,
        max_team=args.max_team,
    )[: args.limit]
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    print(f"Found {len(res)} Indian startup roles:")
    for r in res:
        print(f"- [{r['Company']} | {r['City Hub']} | {r['Batch / Round']}] {r['Role/Title']} -> {r['Application Link']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
