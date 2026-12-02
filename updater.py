"""Master updater for India-Startups-Hiring: CSVs, JSON, RSS 2.0, Link Health & README."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as xml_escape

from link_checker import check_links_health
from sync_india_startups import is_effective_founding, sync_india_startups

REPO_ROOT = Path(__file__).resolve().parent
STARTUPS_CSV = REPO_ROOT / "India_Startups_Directory.csv"
JOBS_CSV = REPO_ROOT / "India_Startup_Jobs.csv"
JSON_PATH = REPO_ROOT / "data" / "india_startups_hub.json"
HISTORY_PATH = REPO_ROOT / "data" / "history.json"
LINK_HEALTH_PATH = REPO_ROOT / "data" / "link_health.json"
RSS_PATH = REPO_ROOT / "assets" / "feed.xml"
SOURCES_PATH = REPO_ROOT / "sources.json"
README_PATH = REPO_ROOT / "README.md"

STARTUP_FIELDS = [
    "Company",
    "Ecosystem",
    "Batch / Round",
    "Stage",
    "VC Backers",
    "Team Size",
    "Size Tier",
    "City Hub",
    "Industry",
    "One-Liner",
    "ATS Source",
    "Open Roles",
    "Website",
    "Career Link",
]

JOB_FIELDS = [
    "Company",
    "Role/Title",
    "Role Track",
    "Experience",
    "Ecosystem",
    "Stage",
    "Batch / Round",
    "VC Backers",
    "Team Size",
    "Size Tier",
    "Founding Signal",
    "Salary / ESOPs",
    "Stage Benchmark",
    "OSS Repo",
    "Country",
    "City Hub",
    "Location",
    "Work Mode",
    "Posted Date",
    "Fetched At",
    "Last Verified",
    "Status",
    "Application Link",
    "Source",
]

STATS_START = "<!-- INDIA_STATS:START -->"
STATS_END = "<!-- INDIA_STATS:END -->"
TABLE_START = "<!-- INDIA_TABLE:START -->"
TABLE_END = "<!-- INDIA_TABLE:END -->"


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(r) for r in csv.DictReader(fh)]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in fieldnames})


def generate_rss_feed(
    jobs: list[dict[str, str]],
    rss_path: Path = RSS_PATH,
    *,
    max_items: int = 50,
    channel_title: str = "India Startups Hiring — Seed, Series A, YC India & Shark Tank",
    channel_desc: str = "Auto-updated Indian startup jobs across Peak XV, Accel, Lightspeed, YC India & Shark Tank India.",
) -> Path:
    now_rfc = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")
    featured = sorted(
        jobs,
        key=lambda j: (1 if j.get("Posted Date", "unknown") != "unknown" else 0, j.get("Posted Date", "") if j.get("Posted Date", "unknown") != "unknown" else "", 1 if is_effective_founding(j) else 0),
        reverse=True,
    )[:max_items]
    items_xml: list[str] = []
    for j in featured:
        title = xml_escape(f"[{j['Company']} • {j['City Hub']}] {j['Role/Title']}")
        desc = xml_escape(
            f"Ecosystem: {j['Ecosystem']} | Backers: {j['VC Backers']} | Exp: {j.get('Experience', 'Unspecified')} | Posted: {j.get('Posted Date', 'unknown')} | Comp: {j['Salary / ESOPs'] or 'Not disclosed'}"
        )
        guid = xml_escape(f"{j['Company']}::{j['Role/Title']}::{j['Application Link']}")
        items_xml.append(
            "    <item>\n"
            f"      <title>{title}</title>\n"
            f"      <link>{xml_escape(j['Application Link'])}</link>\n"
            f"      <guid isPermaLink=\"false\">{guid}</guid>\n"
            f"      <description>{desc}</description>\n"
            f"      <pubDate>{now_rfc}</pubDate>\n"
            "    </item>"
        )
    rss = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
        f"    <title>{xml_escape(channel_title)}</title>\n"
        "    <link>https://hemant2ai.github.io/India-Startups-Hiring/</link>\n"
        f"    <description>{xml_escape(channel_desc)}</description>\n"
        f"    <lastBuildDate>{now_rfc}</lastBuildDate>\n"
        + "\n".join(items_xml)
        + "\n  </channel>\n</rss>\n"
    )
    rss_path.parent.mkdir(parents=True, exist_ok=True)
    rss_path.write_text(rss, encoding="utf-8")
    return rss_path


def generate_cohort_rss_feeds(jobs: list[dict[str, str]], feeds_dir: Path | None = None) -> list[str]:
    """Pre-generate static per-filter RSS feeds for GitHub Pages subscribers."""
    out_dir = feeds_dir or (RSS_PATH.parent / "feeds")
    cohorts: list[tuple[str, str, list[dict[str, str]]]] = [
        ("ai-ml.xml", "AI / ML & Agents Roles — India Startups", [j for j in jobs if j.get("Role Track") == "AI / ML & Agents"]),
        ("fresher-intern.xml", "Intern & Fresher (0-1 yr) Roles — India Startups", [j for j in jobs if j.get("Experience") == "Intern / Fresher (0-1 yr)"]),
        ("founding-builders.xml", "Founding Builders (<=15 / Title) — India Startups", [j for j in jobs if is_effective_founding(j)]),
        ("bengaluru.xml", "Bengaluru Roles — India Startups", [j for j in jobs if j.get("City Hub") == "Bengaluru"]),
        ("delhi-ncr.xml", "Delhi NCR Roles — India Startups", [j for j in jobs if j.get("City Hub") == "Delhi NCR"]),
        ("remote-india.xml", "Remote India Roles — India Startups", [j for j in jobs if j.get("Work Mode") == "Remote" and j.get("Country") == "India"]),
        (
            "seed-series-a.xml",
            "Seed & Series A Roles — India Startups",
            [
                j for j in jobs
                if any(k in str(j.get("Stage", "")).lower() for k in ("pre-seed", "seed", "series a", "pre-series a"))
                and not any(k in str(j.get("Stage", "")).lower() for k in ("scaleup", "unicorn", "series b", "series c", "growth", "public"))
            ],
        ),
        ("shark-tank-d2c.xml", "Shark Tank & D2C Ops Roles — India Startups", [j for j in jobs if "shark" in str(j.get("Ecosystem", "")).lower() or j.get("Role Track") == "D2C & Marketplace Ops"]),
    ]
    written: list[str] = []
    for fname, title, subset in cohorts:
        generate_rss_feed(subset, out_dir / fname, channel_title=title, channel_desc=f"Auto-updated RSS feed: {title}")
        written.append(fname)
    return written


def update_velocity_history(
    startups: list[dict[str, Any]],
    jobs: list[dict[str, str]],
    history_path: Path = HISTORY_PATH,
    *,
    now: datetime | None = None,
) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Track job first-seen timestamps & company role surges across sync runs."""
    cur_dt = now or datetime.now(timezone.utc)
    now_iso = cur_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    has_prior = history_path.exists()
    prev: dict[str, Any] = {}
    if has_prior:
        try:
            loaded = json.loads(history_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                prev = loaded
        except json.JSONDecodeError:
            prev = {}

    prev_seen: dict[str, str] = prev.get("job_first_seen") if isinstance(prev.get("job_first_seen"), dict) else {}
    prev_counts: dict[str, int] = prev.get("prev_company_counts") if isinstance(prev.get("prev_company_counts"), dict) else {}

    updated_seen: dict[str, str] = {}
    job_meta: dict[str, dict[str, Any]] = {}
    cutoff_new = cur_dt - timedelta(hours=48)
    cutoff_prune = cur_dt - timedelta(days=60)

    for k, ts in prev_seen.items():
        try:
            dt = datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
            if dt >= cutoff_prune:
                updated_seen[k] = ts
        except ValueError:
            pass

    prev_active: set[str] = set(prev.get("active_urls") or prev_seen.keys())
    cur_links: set[str] = set()
    trusted_cutoff = cur_dt - timedelta(days=3)

    for j in jobs:
        lk = str(j.get("Application Link") or "").strip()
        if not lk:
            continue
        cur_links.add(lk)
        pdate = str(j.get("Posted Date") or "").strip()
        has_valid_date = bool(re.match(r"^\d{4}-\d{2}-\d{2}$", pdate))
        if lk in prev_seen:
            fs = prev_seen[lk]
        elif not has_prior and has_valid_date:
            fs = f"{pdate}T00:00:00Z"
        else:
            fs = now_iso
        updated_seen[lk] = fs
        try:
            fs_dt = datetime.strptime(fs[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
        except ValueError:
            fs_dt = cur_dt
        is_recent_post = False
        if has_valid_date:
            try:
                p_dt = datetime.strptime(pdate, "%Y-%m-%d").replace(tzinfo=timezone.utc)
                is_recent_post = p_dt >= trusted_cutoff
            except ValueError:
                is_recent_post = False
        job_meta[lk] = {"first_seen": fs, "is_new_today": is_recent_post and (fs_dt >= cutoff_new)}

    removed_urls = sorted(prev_active - cur_links) if has_prior else []

    cur_counts: dict[str, int] = {}
    spikes: list[dict[str, Any]] = []
    for s in startups:
        comp = str(s.get("Company") or "")
        key = comp.strip().lower()
        cnt = int(s.get("Open Roles") or 0)
        cur_counts[key] = cnt
        delta = (cnt - int(prev_counts.get(key, cnt))) if has_prior else 0
        s["hiring_delta"] = delta
        if delta >= 2:
            spikes.append({"Company": comp, "Ecosystem": s.get("Ecosystem", ""), "Open Roles": cnt, "delta": delta})

    history_path.parent.mkdir(parents=True, exist_ok=True)
    history_path.write_text(
        json.dumps(
            {
                "last_run_at": now_iso,
                "job_first_seen": updated_seen,
                "active_urls": sorted(cur_links),
                "removed_count": len(removed_urls),
                "recently_removed": removed_urls[:100],
                "prev_company_counts": cur_counts,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    spikes.sort(key=lambda x: x["delta"], reverse=True)
    return job_meta, spikes


def _load_link_health(path: Path = LINK_HEALTH_PATH) -> dict[str, Any]:
    if not path.exists():
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}
    except json.JSONDecodeError:
        return {"checked_at": "", "total_urls": 0, "summary": {}, "urls": {}}


def _replace_block(text: str, start: str, end: str, body: str) -> str:
    pat = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    return pat.sub(f"{start}\n{body}\n{end}", text, count=1) if pat.search(text) else text


def _md(val: str) -> str:
    return (val or "").replace("|", "\\|").replace("\n", " ").strip()


def update_readme(
    startups: list[dict[str, Any]],
    jobs: list[dict[str, str]],
    payload: dict[str, Any],
    readme_path: Path = README_PATH,
) -> None:
    if not readme_path.exists():
        return
    ecos = Counter(s.get("Ecosystem", "") for s in startups)
    cities = Counter(j.get("City Hub", "") for j in jobs)
    tracks = Counter(j.get("Role Track", "") for j in jobs)

    stats_md = (
        f"- **Last Auto-Sync:** `{payload['generated_at']}`\n"
        f"- **Tracked Indian Startups:** `{len(startups)}` startups (**{payload['pitch_shows_count']}** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **{ecos.get('YC India', 0)}** YC India • **{payload['rainmatter_count']}** Rainmatter • Peak XV / Accel / Lightspeed)\n"
        f"- **Live Open Indian Roles:** `{len(jobs)}` active roles (**{payload.get('new_jobs_count', 0)}** New < 48h • **{payload['founding_count']}** Founding Builders ≤15/Title)\n"
        f"- **Top Hubs:** " + ", ".join(f"{k} (`{v}`)" for k, v in cities.most_common(5)) + "\n"
        f"- **Top Role Tracks:** " + ", ".join(f"{k} (`{v}`)" for k, v in tracks.most_common(5))
    )

    lines = [
        "| Startup | Role | City / Mode | Track | Ecosystem / Backers | Team | Apply |",
        "|---|---|---|---|---|---:|---|",
    ]
    for j in jobs[:30]:
        lines.append(
            f"| **{_md(j['Company'])}** | {_md(j['Role/Title'])} | {_md(j['City Hub'])} ({_md(j['Work Mode'])}) | "
            f"`{_md(j['Role Track'])}` | {_md(j['Ecosystem'])} ({_md(j['VC Backers'])}) | {_md(j['Team Size'])} | [Apply]({j['Application Link']}) |"
        )
    if len(jobs) > 30:
        lines.append(
            f"\n*Showing 30 of {len(jobs)} live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, "
            f"& Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*"
        )

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(*, sync_network: bool = True, check_links: bool = False) -> dict[str, Any]:
    if sync_network:
        synced = sync_india_startups(SOURCES_PATH)
        startups = synced["startups"]
        jobs = synced["jobs"]
        funding_news = synced["funding_news"]
        funding_patterns = synced.get("funding_patterns") or {}
        board_health = synced.get("board_health") or {}
        warnings = synced["warnings"]
    else:
        startups = load_csv(STARTUPS_CSV)
        jobs = load_csv(JOBS_CSV)
        prev = {}
        if JSON_PATH.exists():
            try:
                prev = json.loads(JSON_PATH.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                prev = {}
        funding_news = prev.get("funding_news", [])
        funding_patterns = prev.get("funding_patterns", {})
        board_health = {}
        warnings = []

    role_counts = Counter(j["Company"].strip().lower() for j in jobs)
    for s in startups:
        s["Open Roles"] = str(role_counts.get(str(s["Company"]).strip().lower(), 0))
    startups.sort(
        key=lambda s: (
            int(s.get("Open Roles") or 0) > 0,
            1 if s.get("Ecosystem") == "Shark Tank India" else 0,
            int(s.get("Open Roles") or 0),
        ),
        reverse=True,
    )

    probe_urls = [
        str(s.get("Career Link") or "")
        for s in startups
        if str(s.get("Career Link") or "").startswith(("http://", "https://"))
        and "ycombinator.com/companies/" not in str(s.get("Career Link") or "")
    ]
    lh = check_links_health(probe_urls, LINK_HEALTH_PATH) if check_links else _load_link_health()
    url_map = lh.get("urls") or {}
    for s in startups:
        s["link_status"] = (url_map.get(s.get("Career Link", "")) or {}).get("status", "unchecked")

    write_csv(STARTUPS_CSV, STARTUP_FIELDS, startups)
    write_csv(JOBS_CSV, JOB_FIELDS, jobs)

    job_vel, hiring_spikes = update_velocity_history(startups, jobs)
    spike_cos = {s["Company"].strip().lower() for s in hiring_spikes}
    recently_removed: list[str] = []
    if HISTORY_PATH.exists():
        try:
            recently_removed = json.loads(HISTORY_PATH.read_text(encoding="utf-8")).get("recently_removed", [])
        except json.JSONDecodeError:
            recently_removed = []

    enriched_jobs = [
        {
            **j,
            "is_founding_builder": is_effective_founding(j),
            "is_seed_stage": (
                any(k in str(j.get("Stage", "")).lower() for k in ("pre-seed", "seed", "series a", "pre-series a"))
                and not any(k in str(j.get("Stage", "")).lower() for k in ("scaleup", "unicorn", "series b", "series c", "growth", "public"))
            ),
            "salary_disclosed": bool((j.get("Salary / ESOPs") or "").strip()),
            "first_seen": (job_vel.get(j.get("Application Link", "")) or {}).get("first_seen", j.get("Posted Date", "")),
            "is_new_today": bool((job_vel.get(j.get("Application Link", "")) or {}).get("is_new_today", False)),
            "is_hiring_spike": j.get("Company", "").strip().lower() in spike_cos,
        }
        for j in jobs
    ]
    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "as_of_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "total_startups": len(startups),
        "total_jobs": len(jobs),
        "new_jobs_count": sum(1 for j in enriched_jobs if j["is_new_today"]),
        "hiring_spikes_count": len(hiring_spikes),
        "hiring_spikes": hiring_spikes,
        "seed_jobs_count": sum(1 for j in enriched_jobs if j["is_seed_stage"]),
        "founding_count": sum(1 for j in enriched_jobs if j["is_founding_builder"]),
        "salary_disclosed_count": sum(1 for j in enriched_jobs if j["salary_disclosed"]),
        "shark_tank_count": sum(1 for s in startups if s.get("Ecosystem") == "Shark Tank India"),
        "pitch_shows_count": sum(
            1
            for s in startups
            if s.get("Ecosystem") in ("Shark Tank India", "WTFund (≤25)", "Bharat Ke Super Founders", "Pitch To Get Rich")
        ),
        "rainmatter_count": sum(1 for s in startups if s.get("Ecosystem") == "Zerodha Rainmatter"),
        "yc_india_count": sum(1 for s in startups if "YC" in str(s.get("Ecosystem", ""))),
        "city_counts": dict(Counter(j.get("City Hub", "") for j in jobs)),
        "track_counts": dict(Counter(j.get("Role Track", "") for j in jobs)),
        "link_health": {"checked_at": lh.get("checked_at", ""), "total_urls": lh.get("total_urls", 0), "summary": lh.get("summary", {})},
        "sync_health": {
            "boards_ok": board_health.get("ok", 0),
            "boards_empty": board_health.get("empty", 0),
            "boards_failed": board_health.get("failed", []),
            "warnings_count": len(warnings),
        },
        "startups": startups,
        "jobs": enriched_jobs,
        "recently_removed": recently_removed,
        "removed_count": len(recently_removed),
        "funding_news": funding_news,
        "funding_patterns": funding_patterns,
    }
    JSON_PATH.parent.mkdir(parents=True, exist_ok=True)
    JSON_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    generate_rss_feed(jobs)
    generate_cohort_rss_feeds(jobs)
    update_readme(startups, jobs, payload)
    payload["warnings"] = warnings
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Update India-Startups-Hiring datasets and portal JSON.")
    parser.add_argument("--no-sync", action="store_true", help="Rebuild outputs offline from existing CSVs.")
    parser.add_argument("--check-links", action="store_true", help="Verify startup career URLs.")
    args = parser.parse_args()
    res = run_update(sync_network=not args.no_sync, check_links=args.check_links)
    print(
        f"Synced {res['total_startups']} Indian startups ({res['shark_tank_count']} Shark Tank, {res['yc_india_count']} YC India) "
        f"& {res['total_jobs']} live roles ({res['founding_count']} Founding Builders) | Warnings: {len(res['warnings'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
