"""Concurrent HTTP link health checker for India-Startups-Hiring."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "Mozilla/5.0 (compatible; India-Startups-Hiring-LinkCheck/1.0)"
_SOFT_404_URL_TOKENS = ("tenantnotfound.html",)
_SOFT_404_BODY_TOKENS = (
    "invalid-domain-wrapper",
    "<title>page does not exist</title>",
    "<title>404",
)


def detect_soft_404(final_url: str, body_snippet: str) -> str:
    """Detect ATS skeleton/error pages that falsely return HTTP 200."""
    low_url = (final_url or "").lower()
    low_body = (body_snippet or "").lower()
    for tok in _SOFT_404_URL_TOKENS:
        if tok in low_url:
            return tok
    for tok in _SOFT_404_BODY_TOKENS:
        if tok in low_body:
            return tok
    if ".keka.com/careers" in low_url and "/ats/documents/" not in low_body:
        return "keka_unconfigured_portal"
    return ""


def probe_url(url: str, timeout: int = 6) -> dict[str, Any]:
    headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml,*/*"}
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            code = int(getattr(resp, "status", 200))
            if code >= 400:
                return {"status": "broken", "code": code}
            final_url = str(resp.geturl() or url)
            ctype = str(resp.headers.get("Content-Type") or "").lower()
            snippet = resp.read(16384).decode("utf-8", errors="ignore") if ("html" in ctype or not ctype) else ""
            reason = detect_soft_404(final_url, snippet)
            if reason:
                return {"status": "broken", "code": 404, "reason": reason}
            return {"status": "ok", "code": code}
    except urllib.error.HTTPError as exc:
        code = int(exc.code)
        if code in (401, 403, 429):
            return {"status": "protected", "code": code}
        if code in (404, 410):
            return {"status": "broken", "code": code}
        return {"status": "unreachable", "code": code}
    except (urllib.error.URLError, TimeoutError, ValueError, OSError):
        return {"status": "unreachable", "code": 0}


def check_links_health(
    urls_iterable: list[str],
    output_path: Path,
    *,
    timeout: int = 6,
    max_workers: int = 12,
    probe_fn: Any = probe_url,
) -> dict[str, Any]:
    urls = sorted({str(u or "").strip() for u in urls_iterable if str(u or "").strip().startswith(("http://", "https://"))})
    results: dict[str, dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futs = {pool.submit(probe_fn, u, timeout): u for u in urls}
        for fut in as_completed(futs):
            u = futs[fut]
            try:
                results[u] = fut.result()
            except Exception:
                results[u] = {"status": "unreachable", "code": 0}

    counts = Counter(v["status"] for v in results.values())
    report = {
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_urls": len(urls),
        "summary": {
            "ok": counts.get("ok", 0),
            "protected": counts.get("protected", 0),
            "broken": counts.get("broken", 0),
            "unreachable": counts.get("unreachable", 0),
        },
        "urls": results,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report
