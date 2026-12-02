"""Targeted webhook digest builder for India Seed, Series A, YC India & Shark Tank roles."""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from pathlib import Path
from typing import Any

from updater import JSON_PATH


def build_digest(
    payload: dict[str, Any],
    *,
    max_roles: int = 8,
    city: str = "",
    track: str = "",
    experience: str = "",
) -> str:
    jobs = payload.get("jobs", [])
    if city:
        jobs = [j for j in jobs if city.lower() in str(j.get("City Hub", "")).lower()]
    if track:
        jobs = [j for j in jobs if track.lower() in str(j.get("Role Track", "")).lower()]
    if experience:
        jobs = [j for j in jobs if experience.lower() in str(j.get("Experience", "")).lower()]

    top = [j for j in jobs if j.get("is_new_today")][:max_roles] or [j for j in jobs if j.get("is_founding_builder")][:max_roles] or jobs[:max_roles]
    news = (payload.get("funding_news") or [])[:3]

    lines = [
        f"🇮🇳 **India Startups Hiring Digest** ({payload.get('as_of_date', '')})",
        f"Startups: **{payload.get('total_startups', 0)}** ({payload.get('shark_tank_count', 0)} Shark Tank) | Live Roles: **{len(jobs)}**",
        "",
        "**Featured Early-Stage Roles:**",
    ]
    for r in top:
        lines.append(f"- **{r['Company']}** ({r['City Hub']} • {r.get('Experience', 'Unspecified')} • {r.get('Posted Date', 'unknown')}): {r['Role/Title']} → {r['Application Link']}")
    if news:
        lines.append("\n**Indian Funding Radar:**")
        for n in news:
            lines.append(f"- [{n.get('source', 'News')}] {n.get('title', '')} → {n.get('link', '')}")
    return "\n".join(lines)


def send_webhook(text: str, webhook_url: str) -> int:
    body = json.dumps({"content": text, "text": text}).encode("utf-8")
    req = urllib.request.Request(webhook_url, data=body, headers={"Content-Type": "application/json", "User-Agent": "IndiaStartupsBot/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return int(getattr(resp, "status", 200))


def send_telegram(text: str, bot_token: str, chat_id: str) -> int:
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    body = json.dumps({"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True}).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": "IndiaStartupsBot/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return int(getattr(resp, "status", 200))


def main() -> int:
    p = argparse.ArgumentParser(description="Send India Startups Hiring digest to Discord/Slack/Telegram.")
    p.add_argument("--city", default="", help="Optional City Hub filter (e.g. Bengaluru)")
    p.add_argument("--track", default="", help="Optional Role Track filter (e.g. AI)")
    p.add_argument("--experience", default="", help="Optional Experience filter (e.g. Intern)")
    args = p.parse_args()

    data = json.loads(Path(JSON_PATH).read_text(encoding="utf-8"))
    msg = build_digest(data, city=args.city, track=args.track, experience=args.experience)
    hook = os.environ.get("WEBHOOK_URL", "").strip()
    tg_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    tg_chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    sent = False
    if hook:
        status = send_webhook(msg, hook)
        print(f"Sent India digest webhook ({status}).")
        sent = True
    if tg_token and tg_chat:
        status = send_telegram(msg, tg_token, tg_chat)
        print(f"Sent Telegram digest ({status}).")
        sent = True
    if not sent:
        print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
