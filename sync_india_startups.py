"""Live India startups sync: Ashby, Greenhouse, Lever, Keka, Rainmatter, YC India & Funding RSS."""

from __future__ import annotations

import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "India-Startups-Hiring-Bot/1.0 (+https://github.com/hemant2ai/India-Startups-Hiring)"
DEFAULT_TIMEOUT = 15
MAX_JOBS_PER_COMPANY = 35

_EXP_YRS_RE = re.compile(r"\b(\d{1,2})\s*(?:\+|-\s*\d{1,2}|to\s*\d{1,2})?\s*(?:\+\s*)?(?:years?|yrs?)\b", re.I)

_SAL_USD_RE = re.compile(r"([$€£])\s*(\d{2,3}(?:,\d{3})+|\d{2,3}\s*[kK])\s*(?:-|–|—|to)\s*(?:[$€£])?\s*(\d{2,3}(?:,\d{3})+|\d{2,3}\s*[kK])")
_SAL_INR_RE = re.compile(r"(?:₹|INR|Rs\.?)\s*(\d{1,3}(?:\.\d+)?)\s*(?:-|–|to)\s*(?:₹|INR|Rs\.?)?\s*(\d{1,3}(?:\.\d+)?)\s*(?:LPA|Lakhs?|L)\b", re.I)
_FUNDING_RE = re.compile(r"\b(raises?|raised|secures?|secured|closes?|seed|series\s+[abcde]|funding|shark tank|public company|ipo|buyback|layoffs?|acquires?|\$\d+(?:\.\d+)?[mb]|(?:₹|rs\.?)\s*\d+(?:\.\d+)?\s*cr)\b", re.I)
_COMPANY_HINT_RE = re.compile(r"^(?:[A-Za-z&.\- ]{0,42}?\bstartup\s+)?([A-Z][A-Za-z0-9.&\- ]{1,30}?)\s+(?:raises?|secures?|closes?|lands?|nabs?|bags?|converts?|plans?|acquires?)\b")
_AMOUNT_RE = re.compile(r"([$€£]\s*\d+(?:\.\d+)?\s*(?:M|Mn|million|B|k)|(?:₹|Rs\.?|INR)\s*\d+(?:\.\d+)?\s*(?:Cr|Crore|L|Lakh)?)\b", re.I)
_STAGE_RE = re.compile(r"\b(Pre-Seed|Extended\s+Seed|Seed|Series\s+[A-E]|Pre-Series\s+[A-C]|Shark Tank|WTFund|Super Founders|IPO)\b", re.I)
_KEKA_TENANT_RE = re.compile(r"/ats/documents/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})/", re.I)
_HTML_LINK_RE = re.compile(r'<a[^>]+href=["\'](https?://[^"\']+)["\'][^>]*>(.*?)</a>', re.S | re.I)

_ENG_TRACKS = {"Founding Engineer", "AI / ML & Agents", "Systems & Infra", "Product & Full-Stack"}


def _fetch_text(url: str, timeout: int = DEFAULT_TIMEOUT) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT) -> Any:
    return json.loads(_fetch_text(url, timeout=timeout))


def _strip_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", raw or "")).strip()


def classify_size_tier(team_size: int | None) -> str:
    n = int(team_size or 0)
    if n <= 0:
        return "Seed / Early"
    if n <= 10:
        return "True Founding (1–10)"
    if n <= 30:
        return "Early Seed (11–30)"
    if n <= 100:
        return "Series A/B (31–100)"
    return "Scaleup / Unicorn (100+)"


_TRACK_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("Operations & People", re.compile(r"\b(recruit\w*|talent|people\s+ops|hr\b|hrbp|human\s+resources|operations|ops\b|chief\s+of\s+staff|finance|controller|account\w*|tax\b|audit\w*|payroll|legal|counsel|compliance|admin\w*|executive\s+assistant|office\s+manager|procurement|facility|vendor)\b", re.I)),
    ("D2C & Marketplace Ops", re.compile(r"\b(marketplace|supply\s+chain|warehouse|merchandising|inventory|fulfillment|logistics|retail\s+ops|category|catalog|sourcing|store\s+manager|city\s+launch|fleet)\b", re.I)),
    ("GTM & Growth", re.compile(r"\b(partnership\w*|gtm|growth|sales|account\s+(?:executive|manager)|bdr|sdr|business\s+development|customer\s+(?:success|support|experience|engineer)|technical\s+support|solutions\s+(?:architect|engineer|consultant)|forward\s+deployed|deployment\s+(?:engineer|strategist|lead|specialist)|implementation\s+(?:engineer|specialist|manager)|marketing|devrel|developer\s+advocate|brand|content|copywriter|social\s+media|seo|community|communications|revops|revenue\s+operations|presales|pre-sales)\b", re.I)),
    ("Product Management", re.compile(r"\b(product\s+manager|associate\s+product|group\s+product|program\s+manager|project\s+manager|product\s+owner|product\s+analyst|apm\b|tpm\b|scrum\s+master)\b", re.I)),
    ("Design & UX", re.compile(r"\b(ui/ux|ux\s+design\w*|ui\s+design\w*|product\s+design\w*|visual\s+design\w*|graphic\s+design\w*|founding\s+design\w*|brand\s+design\w*|motion\s+design\w*|video\s+editor|design\s+lead|illustrator)\b", re.I)),
    ("Founding Engineer", re.compile(r"\b(founding\b|0\s*to\s*1|0-to-1|employee\s*#?1|first\s+engineer)\b", re.I)),
    ("AI / ML & Agents", re.compile(r"\b(ai|ml|machine\s+learning|deep\s+learning|llm|genai|agent\w*|research\s+scientist|inference|applied\s+scientist|data\s+scientist|nlp|computer\s+vision|mlops)\b", re.I)),
    ("Systems & Infra", re.compile(r"\b(systems?|distributed|rust|kernel|infra\w*|platform|sre|devops|devsecops|cloud|kubernetes|network\w*|security|cyber\w*|appsec|backend|back-end|member\s+of\s+technical\s+staff|data\s+engineer\w*|analytics\s+engineer\w*|data\s+analyst|business\s+analyst|bi\s+analyst|database|dba|embedded|firmware|hardware|site\s+reliability)\b", re.I)),
    ("Product & Full-Stack", re.compile(r"\b(full[\s-]?stack|front[\s-]?end|frontend|product\s+engineer|design\s+engineer|software\s+engineer|software\s+developer|sde[\s-]?[1234i]*|ios|android|mobile|flutter|react|typescript|node\.?js|python|java\b|golang|qa\b|sdet|test\s+engineer|automation\s+engineer|engineer|developer)\b", re.I)),
)


def classify_role_track(title: str) -> str:
    """Word-boundary role track classifier minimizing ambiguous Generalist fallback."""
    t = title or ""
    for track, pat in _TRACK_RULES:
        if pat.search(t):
            return track
    return "Generalist / Ops"


def is_effective_founding(row: dict[str, Any]) -> bool:
    if row.get("Role Track") == "Founding Engineer":
        return True
    ts_raw = str(row.get("Team Size") or "")
    return ts_raw.isdigit() and int(ts_raw) <= 15 and row.get("Role Track") in _ENG_TRACKS


def infer_experience_level(title: str, description: str = "") -> str:
    """Classify role seniority into 4 candidate-friendly India experience bands."""
    t = (title or "").lower()
    if any(
        k in t
        for k in (
            "intern", "internship", "fresher", "trainee", "apprentice",
            "new grad", "campus", "graduate", "entry level", "entry-level",
        )
    ):
        return "Intern / Fresher (0-1 yr)"
    if any(
        k in t
        for k in (
            "staff ", "principal", "distinguished", "architect", "vp ", "vice president",
            "head of", "director", "cto", "chief ", "engineering manager", "tech lead",
            "team lead", "lead ", "sde-4", "sde 4", "sde iv",
        )
    ):
        return "Staff / Lead (6+ yrs)"
    if any(
        k in t
        for k in (
            "senior", "sr.", "sr ", "sde-3", "sde 3", "sde iii",
            "sde-2", "sde 2", "sde ii", "manager", "mid-senior",
        )
    ):
        return "Mid-Senior (3-6 yrs)"
    if any(k in t for k in ("junior", "jr.", "jr ", "associate", "sde-1", "sde 1", "sde i", "founding")):
        return "Early Career (1-3 yrs)"

    plain = _strip_html(description).lower()
    if "internship" in plain[:300] or "entry level" in plain[:300]:
        return "Intern / Fresher (0-1 yr)"
    yrs = [int(m.group(1)) for m in _EXP_YRS_RE.finditer(plain[:2500]) if 0 <= int(m.group(1)) <= 20]
    if yrs:
        top = max(yrs)
        if top <= 1:
            return "Intern / Fresher (0-1 yr)"
        if top <= 3:
            return "Early Career (1-3 yrs)"
        if top <= 6:
            return "Mid-Senior (3-6 yrs)"
        return "Staff / Lead (6+ yrs)"
    return "Unspecified"


_NON_INDIA_LOC_RE = re.compile(
    r"\b(united states|usa|u\.s\.a?|san francisco|new york|nyc|seattle|austin|boston|chicago|los angeles|california|texas|london|united kingdom|uk|singapore|dubai|uae|canada|toronto|vancouver|germany|berlin|europe|eu|australia|sydney|melbourne|japan|tokyo|emea|latam|north america|remote\s*[-–/(]\s*us|us\s+remote)\b",
    re.I,
)
_INDIA_CITY_MAP = (
    (("bengaluru", "bangalore"), "Bengaluru"),
    (("gurgaon", "gurugram", "noida", "delhi", "ncr"), "Delhi NCR"),
    (("mumbai", "thane", "navi mumbai"), "Mumbai"),
    (("hyderabad",), "Hyderabad"),
    (("pune",), "Pune"),
    (("chennai",), "Chennai"),
    (("jaipur",), "Jaipur"),
    (("ahmedabad", "surat"), "Gujarat"),
    (("kolkata",), "Kolkata"),
    (("kochi",), "Kochi"),
    (("indore",), "Indore"),
    (("chandigarh",), "Chandigarh"),
    (("coimbatore",), "Coimbatore"),
)


def infer_country_and_city(location: str, fallback: str = "") -> tuple[str, str, str]:
    loc = (location or "").strip()
    low = loc.lower()
    if any(k in low for k in ("remote", "anywhere", "work from home", "wfh", "distributed")):
        mode = "Remote"
    elif "hybrid" in low:
        mode = "Hybrid"
    else:
        mode = "Onsite"

    for keys, label in _INDIA_CITY_MAP:
        if any(k in low for k in keys):
            return "India", label, mode
    if "india" in low or re.search(r",\s*in\b", low):
        return "India", ("Remote India" if mode == "Remote" else (fallback or "India")), mode
    if _NON_INDIA_LOC_RE.search(loc):
        country = "US" if re.search(r"\b(united states|usa|u\.s\.a?|san francisco|new york|nyc|seattle|austin|boston|chicago|los angeles|california|texas|remote\s*[-–/(]\s*us|us\s+remote)\b", low) else "Global"
        return country, "US / Global Hub", mode
    return "", ("Remote (Unspecified)" if mode == "Remote" else (fallback or "Unspecified")), mode


def infer_indian_city(location: str, fallback: str = "") -> tuple[str, str]:
    _, city, mode = infer_country_and_city(location, fallback=fallback)
    return city, mode


def is_india_eligible(location: str, company_city: str = "", eco: str = "") -> bool:
    loc = (location or "").strip()
    if loc:
        country, _, _ = infer_country_and_city(loc)
        return country == "India"
    return company_city in {label for _, label in _INDIA_CITY_MAP}


def _fmt_lpa(val: float) -> str:
    lpa = val / 100_000.0
    return f"{int(lpa)}" if abs(lpa - round(lpa)) < 0.05 else f"{lpa:.1f}"


def extract_comp_india(text: str, ashby_comp: Any = None) -> str:
    plain = _strip_html(text)
    m_in = _SAL_INR_RE.search(plain)
    if m_in:
        base = f"₹{m_in.group(1)}–{m_in.group(2)} LPA"
        return f"{base} + ESOPs" if ("esop" in plain.lower() or "equity" in plain.lower()) else base

    sal_str = ""
    if isinstance(ashby_comp, dict):
        for c in ashby_comp.get("summaryComponents") or []:
            if isinstance(c, dict) and str(c.get("compensationType") or "").lower() == "salary" and c.get("minValue"):
                cur = str(c.get("currencyCode") or "USD").upper()
                min_v = float(c["minValue"])
                max_v = float(c["maxValue"]) if c.get("maxValue") else min_v
                if cur == "INR":
                    lo_s, hi_s = _fmt_lpa(min_v), _fmt_lpa(max_v)
                    sal_str = f"₹{lo_s}–{hi_s} LPA" if hi_s != lo_s else f"₹{lo_s} LPA"
                else:
                    sym = {"USD": "$", "EUR": "€", "GBP": "£", "SGD": "S$"}.get(cur, f"{cur} ")
                    lo, hi = int(min_v) // 1000, int(max_v) // 1000
                    sal_str = f"{sym}{lo}k–{sym}{hi}k" if hi > lo else f"{sym}{lo}k"
                break
    if not sal_str:
        for m in _SAL_USD_RE.finditer(plain):
            lo_raw, hi_raw = m.group(2).replace(",", "").lower(), m.group(3).replace(",", "").lower()
            lo = int(float(lo_raw.rstrip("k")) * (1000 if lo_raw.endswith("k") else 1))
            hi = int(float(hi_raw.rstrip("k")) * (1000 if hi_raw.endswith("k") else 1))
            if 30_000 <= lo <= 900_000 and 30_000 <= hi <= 900_000:
                ctx = plain[max(0, m.start() - 35): min(len(plain), m.end() + 35)].lower()
                if any(b in ctx for b in ("stipend", "funding", "valuation", "budget")):
                    continue
                sal_str = f"{m.group(1)}{lo//1000}k–{m.group(1)}{hi//1000}k"
                break

    has_eq = any(k in plain.lower() for k in ("esop", "equity", "stock option"))
    if sal_str and has_eq:
        return f"{sal_str} + ESOPs"
    return sal_str or ("ESOPs / Equity Listed" if has_eq else "")


def estimate_stage_benchmark(row: dict[str, str]) -> str:
    """Do not fabricate salary or ESOP benchmarks when compensation is undisclosed."""
    return ""


def _parse_date(val: Any) -> str:
    if isinstance(val, (int, float)) and val > 0:
        ts = float(val) / 1000.0 if val > 1e11 else float(val)
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    if isinstance(val, str):
        m = re.match(r"(\d{4}-\d{2}-\d{2})", val.strip())
        if m:
            return m.group(1)
    return "unknown"


def _job_row(meta: dict[str, Any], title: str, loc: str, link: str, posted: str, source: str, comp: str, mode_override: str = "", exp_hint: str = "") -> dict[str, str]:
    tsize = int(meta.get("team_size") or 0)
    country, city, inferred_mode = infer_country_and_city(loc, fallback="")
    if not country and source == "SmartRecruiters":
        country = "India"
        if city == "Unspecified":
            city = str(meta.get("city") or "India")
    mode = mode_override or inferred_mode
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    row = {
        "Company": str(meta["organization"]),
        "Role/Title": title,
        "Role Track": classify_role_track(title),
        "Experience": infer_experience_level(title, exp_hint),
        "Ecosystem": str(meta.get("ecosystem") or "VC Backed"),
        "Stage": str(meta.get("stage") or "Seed"),
        "Batch / Round": str(meta.get("batch") or meta.get("stage") or "Seed"),
        "VC Backers": str(meta.get("vc_backers") or "Indian VC"),
        "Team Size": str(tsize) if tsize else "N/A",
        "Size Tier": classify_size_tier(tsize),
        "Founding Signal": "",
        "Salary / ESOPs": comp,
        "Stage Benchmark": "",
        "OSS Repo": str(meta.get("github_repo") or ""),
        "Country": country or "Unspecified",
        "City Hub": city,
        "Location": loc or city,
        "Work Mode": mode,
        "Posted Date": posted,
        "Fetched At": now_iso,
        "Last Verified": now_iso,
        "Status": "active",
        "Application Link": link,
        "Source": source,
    }
    if row["Role Track"] == "Founding Engineer":
        row["Founding Signal"] = "Exact Founding Title"
    elif is_effective_founding(row):
        row["Founding Signal"] = f"Early Builder (Team {tsize})"
    else:
        row["Founding Signal"] = row["Size Tier"]
    return row


def fetch_ashby_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{board['slug']}?includeCompensation=true")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        if not isinstance(job, dict) or job.get("isListed") is False:
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("jobUrl") or job.get("applyUrl") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc = html.unescape(str(job.get("location") or ""))
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        desc = str(job.get("descriptionPlain") or job.get("descriptionHtml") or "")
        comp = extract_comp_india(desc, job.get("compensation"))
        wp = str(job.get("workplaceType") or "").title()
        mode = "Remote" if job.get("isRemote") or wp == "Remote" else (wp if wp in ("Hybrid", "Onsite") else "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("publishedAt")), "Ashby", comp, mode_override=mode, exp_hint=desc))
    return out


def fetch_greenhouse_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{board['slug']}/jobs?content=true")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("absolute_url") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc = html.unescape(str((job.get("location") or {}).get("name") or ""))
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        desc = str(job.get("content") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("first_published") or job.get("updated_at")), "Greenhouse", extract_comp_india(desc), exp_hint=desc))
    return out


def fetch_lever_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    data = fetch_json(f"https://api.lever.co/v0/postings/{board['slug']}?mode=json")
    out: list[dict[str, str]] = []
    for job in (data if isinstance(data, list) else []):
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("text") or "")).strip()
        link = str(job.get("hostedUrl") or job.get("applyUrl") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc = html.unescape(str((job.get("categories") or {}).get("location") or ""))
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        desc = str(job.get("descriptionPlain") or job.get("description") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("createdAt")), "Lever", extract_comp_india(desc), exp_hint=desc))
    return out


def fetch_keka_india(board: dict[str, Any], fetch_json: Any = _fetch_json, fetch_text: Any = _fetch_text) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    portal_html = fetch_text(f"https://{slug}.keka.com/careers/")
    if "TenantNotFound" in portal_html:
        return []
    m = _KEKA_TENANT_RE.search(portal_html)
    if not m:
        return []
    tenant_id = m.group(1)
    data = fetch_json(f"https://{slug}.keka.com/careers/api/embedjobs/default/active/{tenant_id}")
    out: list[dict[str, str]] = []
    for job in (data if isinstance(data, list) else []):
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        jid = job.get("id")
        if not title or not jid:
            continue
        link = f"https://{slug}.keka.com/careers/jobdetails/{jid}"
        locs = job.get("jobLocations") or []
        loc_parts = []
        is_remote = False
        for item in locs:
            if isinstance(item, dict):
                if item.get("isRemote"):
                    is_remote = True
                city_n = str(item.get("city") or item.get("name") or "").strip()
                if city_n:
                    loc_parts.append(city_n)
            elif isinstance(item, str) and item.strip():
                loc_parts.append(item.strip())
        loc = ", ".join(dict.fromkeys(loc_parts)) or ("Remote, India" if is_remote else str(board.get("city") or "India"))
        desc = f"{job.get('excerpt') or ''} {job.get('description') or ''}"
        comp = extract_comp_india(desc)
        sr = job.get("salaryRange")
        if not comp and isinstance(sr, dict) and sr.get("min"):
            lo, hi = sr.get("min"), sr.get("max") or sr.get("min")
            comp = f"₹{lo}–{hi}" if hi != lo else f"₹{lo}"
        mode = "Remote" if is_remote else (str(job.get("jobType") or "") if str(job.get("jobType") or "") in ("Hybrid", "Remote") else "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("publishedOn")), "Keka", comp, mode_override=mode, exp_hint=desc))
    return out


def fetch_workable_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    data = fetch_json(f"https://apply.workable.com/api/v1/widget/accounts/{slug}")
    out: list[dict[str, str]] = []
    for job in (data.get("jobs", []) if isinstance(data, dict) else []):
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("url") or job.get("shortlink") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc_parts = [str(job.get(k) or "").strip() for k in ("city", "state", "country") if job.get(k)]
        loc = ", ".join(dict.fromkeys(loc_parts))
        if job.get("telecommuting") and "remote" not in loc.lower():
            loc = f"Remote, {loc}".strip(", ")
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        mode = "Remote" if job.get("telecommuting") else ""
        desc = str(job.get("description") or job.get("requirements") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("published_on")), "Workable", extract_comp_india(desc), mode_override=mode, exp_hint=desc))
    return out


def fetch_recruitee_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    data = fetch_json(f"https://{slug}.recruitee.com/api/offers")
    out: list[dict[str, str]] = []
    for job in (data.get("offers", []) if isinstance(data, dict) else []):
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("careers_url") or job.get("careers_apply_url") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc_parts = [str(job.get(k) or "").strip() for k in ("city", "country") if job.get(k)]
        loc = str(job.get("location") or ", ".join(dict.fromkeys(loc_parts))).strip()
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        mode = "Remote" if job.get("remote") else ("Hybrid" if job.get("hybrid") else "")
        desc = f"{job.get('description') or ''} {job.get('requirements') or ''}"
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("published_at") or job.get("created_at")), "Recruitee", extract_comp_india(desc), mode_override=mode, exp_hint=desc))
    return out


def fetch_smartrecruiters_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    data = fetch_json(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings?country=in&limit=100")
    out: list[dict[str, str]] = []
    for job in (data.get("content", []) if isinstance(data, dict) else []):
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("name") or "")).strip()
        jid = str(job.get("id") or "").strip()
        link = str(job.get("postingUrl") or (f"https://jobs.smartrecruiters.com/{slug}/{jid}" if jid else "")).strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc_obj = job.get("location") if isinstance(job.get("location"), dict) else {}
        loc_parts = [str(loc_obj.get(k) or "").strip() for k in ("city", "region") if loc_obj.get(k)]
        loc = ", ".join(loc_parts) or "India"
        if loc_obj.get("remote") and "remote" not in loc.lower():
            loc = f"Remote, {loc}"
        mode = "Remote" if loc_obj.get("remote") else ("Hybrid" if loc_obj.get("hybrid") else "")
        exp_label = str((job.get("experienceLevel") or {}).get("label") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("releasedDate")), "SmartRecruiters", "", mode_override=mode, exp_hint=exp_label))
    return out


def fetch_rippling_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    data = fetch_json(f"https://ats.rippling.com/api/v2/board/{slug}/jobs")
    items = data.get("items", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
    out: list[dict[str, str]] = []
    for job in items:
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("name") or job.get("title") or "")).strip()
        link = str(job.get("url") or job.get("hostedUrl") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc_obj = job.get("workLocation") or job.get("location")
        if isinstance(loc_obj, dict):
            loc = ", ".join(str(loc_obj.get(k) or "").strip() for k in ("city", "state", "country", "label") if loc_obj.get(k))
        elif isinstance(loc_obj, list):
            loc = ", ".join(str(x.get("label") or x.get("city") or x) if isinstance(x, dict) else str(x) for x in loc_obj)
        else:
            loc = str(loc_obj or "")
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        desc = str(job.get("description") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("createdAt") or job.get("publishedAt")), "Rippling", extract_comp_india(desc), exp_hint=desc))
    return out


def fetch_pinpoint_india(board: dict[str, Any], fetch_json: Any = _fetch_json) -> list[dict[str, str]]:
    slug = str(board.get("slug") or "").strip()
    if not slug:
        return []
    data = fetch_json(f"https://{slug}.pinpointhq.com/postings.json")
    items = data.get("data", []) if isinstance(data, dict) else (data if isinstance(data, list) else [])
    out: list[dict[str, str]] = []
    for job in items:
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("url") or "").strip()
        if not title or not link.startswith(("http://", "https://")):
            continue
        loc_obj = job.get("location") if isinstance(job.get("location"), dict) else {}
        loc = str(loc_obj.get("name") or loc_obj.get("city") or job.get("location_name") or "").strip()
        if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
            continue
        wp = str(job.get("workplace_type") or "").lower()
        mode = "Remote" if wp == "remote" else ("Hybrid" if wp == "hybrid" else "")
        desc = str(job.get("description") or "")
        out.append(_job_row(board, title, loc, link, _parse_date(job.get("created_at") or job.get("published_at")), "Pinpoint", extract_comp_india(desc), mode_override=mode, exp_hint=desc))
    return out


_JSONLD_RE = re.compile(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', re.S | re.I)


def fetch_jsonld_careers(board: dict[str, Any], fetch_text: Any = _fetch_text) -> list[dict[str, str]]:
    """Universal schema.org/JobPosting JSON-LD parser for PyjamaHR, Darwinbox, and custom career pages."""
    url = str(board.get("career_url") or board.get("url") or "").strip()
    if not url:
        return []
    raw = fetch_text(url)
    out: list[dict[str, str]] = []
    for block in _JSONLD_RE.findall(raw):
        try:
            parsed = json.loads(block)
        except Exception:
            continue
        items = parsed if isinstance(parsed, list) else (parsed.get("@graph", [parsed]) if isinstance(parsed, dict) else [])
        for job in items:
            if not isinstance(job, dict) or job.get("@type") != "JobPosting":
                continue
            title = html.unescape(str(job.get("title") or "")).strip()
            link = str(job.get("url") or url).strip()
            if not title or not link.startswith(("http://", "https://")):
                continue
            jloc = job.get("jobLocation")
            if isinstance(jloc, list):
                jloc = jloc[0] if jloc else {}
            addr = (jloc.get("address") if isinstance(jloc, dict) else {}) or {}
            if isinstance(addr, dict):
                loc = ", ".join(str(addr.get(k) or "").strip() for k in ("addressLocality", "addressRegion", "addressCountry") if addr.get(k))
            else:
                loc = str(addr or "")
            if str(job.get("jobLocationType") or "").upper() == "TELECOMMUTE" and "remote" not in loc.lower():
                loc = f"Remote, {loc}".strip(", ")
            if not is_india_eligible(loc, str(board.get("city") or ""), str(board.get("ecosystem") or "")):
                continue
            desc = str(job.get("description") or "")
            out.append(_job_row(board, title, loc, link, _parse_date(job.get("datePosted")), "JSON-LD Careers", extract_comp_india(desc), exp_hint=desc))
    return out


_NEXT_DATA_RE = re.compile(r'<script[^>]+id=["\']__NEXT_DATA__["\'][^>]*>(.*?)</script>', re.S | re.I)
_GETRO_STAGE_MAP = {
    "pre_seed": "Pre-Seed",
    "seed": "Seed",
    "series_a": "Series A",
    "series_b": "Series B",
    "series_c": "Series C",
    "series_d": "Growth",
    "growth": "Growth",
    "ipo": "Unicorn / Scaleup",
}


_AGGREGATOR_HOSTS = ("linkedin.com", "naukri.com", "indeed.com", "glassdoor.com", "wellfound.com", "instahyre.com", "cutshort.io", "hirist.tech", "foundit.in")


def _is_direct_ats_url(link: str) -> bool:
    try:
        host = urllib.parse.urlparse(link).netloc.lower()
        return bool(host) and not any(bad in host for bad in _AGGREGATOR_HOSTS)
    except Exception:
        return False


def fetch_getro_vc_india(board: dict[str, Any], fetch_text: Any = _fetch_text) -> list[dict[str, str]]:
    """Fetch India-eligible portfolio roles from Getro-powered VC job boards via SSR __NEXT_DATA__."""
    url = str(board.get("url") or "").strip()
    if not url:
        return []
    raw = fetch_text(url)
    m = _NEXT_DATA_RE.search(raw)
    if not m:
        return []
    data = json.loads(m.group(1))
    found = (((data.get("props") or {}).get("pageProps") or {}).get("initialState") or {}).get("jobs", {}).get("found") or []
    out: list[dict[str, str]] = []
    vc_name = str(board.get("vc_name") or board.get("organization") or "Indian VC")
    for job in found:
        if not isinstance(job, dict):
            continue
        title = html.unescape(str(job.get("title") or "")).strip()
        link = str(job.get("url") or "").strip()
        if not title or not link.startswith(("http://", "https://")) or not _is_direct_ats_url(link):
            continue
        locs = job.get("locations") or []
        loc = ", ".join(str(x).strip() for x in locs if str(x).strip()) if isinstance(locs, list) else str(locs or "")
        if not is_india_eligible(loc):
            continue
        org = job.get("organization") if isinstance(job.get("organization"), dict) else {}
        org_name = html.unescape(str(org.get("name") or "")).strip()
        if not org_name:
            continue
        raw_stage = str(org.get("stage") or "").lower().strip()
        stage = _GETRO_STAGE_MAP.get(raw_stage, "Seed / Growth")
        meta = {
            "organization": org_name,
            "vc_backers": str(board.get("vc_backers") or vc_name),
            "ecosystem": str(board.get("ecosystem") or f"VC Portfolio ({vc_name})"),
            "stage": stage,
            "batch": stage,
            "team_size": 0,
            "city": "",
        }
        posted = _parse_date(job.get("createdAt") or job.get("postedAt") or job.get("publishedAt"))
        out.append(_job_row(meta, title, loc, link, posted, f"VC Board ({vc_name})", ""))
    return out


_RM_CARD_RE = re.compile(r'<li[^>]+class=["\'][^"\']*portfolio-card[^"\']*["\'][^>]*>(.*?)</li>', re.S | re.I)
_RM_DESC_RE = re.compile(r'<p[^>]+class=["\'][^"\']*description[^"\']*["\'][^>]*>(.*?)</p>', re.S | re.I)
_RM_CAT_RE = re.compile(r'/screenshots/([a-z0-9_-]+)/', re.I)


def fetch_rainmatter_portfolio(cfg: dict[str, Any], fetch_text: Any = _fetch_text) -> list[dict[str, Any]]:
    if not cfg.get("enabled", True):
        return []
    url = str(cfg.get("portfolio_url") or "https://rainmatter.com/portfolio/").strip()
    raw = fetch_text(url)
    skip_hosts = ("rainmatter.com", "zerodha.com", "twitter.com", "x.com", "linkedin.com", "youtube.com", "instagram.com", "facebook.com")
    out: list[dict[str, Any]] = []
    seen: set[str] = set()

    cards = _RM_CARD_RE.findall(raw)
    if cards:
        for card in cards:
            lm = _HTML_LINK_RE.search(card)
            if not lm:
                continue
            href, inner = lm.group(1), lm.group(2)
            if any(h in href.lower() for h in skip_hosts):
                continue
            name = re.sub(r"\s+", " ", _strip_html(inner)).strip()
            if not name or len(name) < 2 or len(name) > 64 or name.lower() in seen:
                continue
            seen.add(name.lower())
            dm = _RM_DESC_RE.search(card)
            desc = re.sub(r"\s+", " ", _strip_html(dm.group(1))).strip()[:180] if dm else ""
            cm = _RM_CAT_RE.search(card)
            industry = cm.group(1).replace("-", " ").title() if cm else "Rainmatter Portfolio"
            out.append(
                {
                    "Company": name,
                    "Ecosystem": "Zerodha Rainmatter",
                    "Batch / Round": "Rainmatter Portfolio",
                    "Stage": "Portfolio",
                    "VC Backers": "Zerodha Rainmatter",
                    "Team Size": "N/A",
                    "Size Tier": "Portfolio",
                    "City Hub": "India",
                    "Industry": industry,
                    "One-Liner": desc,
                    "ATS Source": "Portfolio Website",
                    "Website": href,
                    "Career Link": "",
                }
            )
        return out

    for href, inner in _HTML_LINK_RE.findall(raw):
        low_href = href.lower()
        if any(h in low_href for h in skip_hosts):
            continue
        name = re.sub(r"\s+", " ", _strip_html(inner)).strip()
        if not name or len(name) < 2 or len(name) > 48:
            continue
        key = name.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(
            {
                "Company": name,
                "Ecosystem": "Zerodha Rainmatter",
                "Batch / Round": "Rainmatter Portfolio",
                "Stage": "Portfolio",
                "VC Backers": "Zerodha Rainmatter",
                "Team Size": "N/A",
                "Size Tier": "Portfolio",
                "City Hub": "India",
                "Industry": "",
                "One-Liner": "",
                "ATS Source": "Portfolio Website",
                "Website": href,
                "Career Link": "",
            }
        )
    return out


def _domain_stem(website: str) -> str:
    try:
        host = urllib.parse.urlparse(website).netloc.lower().removeprefix("www.")
        return re.sub(r"[^a-z0-9-]", "", host.split(".")[0])
    except Exception:
        return ""


def _board_matches_company(board_name: str, target_org: str, website: str = "") -> bool:
    """Verify an auto-probed ATS board actually belongs to the target company."""
    b_norm = re.sub(r"[^a-z0-9]+", " ", (board_name or "").lower()).strip()
    t_norm = re.sub(r"[^a-z0-9]+", " ", (target_org or "").lower()).strip()
    stem = _domain_stem(website)
    if not b_norm:
        return len(re.sub(r"[^a-z0-9]", "", t_norm)) >= 4
    t_tokens = {tok for tok in t_norm.split() if len(tok) >= 3 and tok not in ("inc", "labs", "tech", "india", "technologies", "private", "limited")}
    if stem and len(stem) >= 4 and stem in b_norm.replace(" ", ""):
        return True
    if any(tok in b_norm for tok in t_tokens):
        return True
    return False


def _probe_india_ats(meta: dict[str, Any], fetch_json: Any) -> tuple[str, str, list[dict[str, str]]]:
    slugs = [s for s in (str(meta.get("slug") or ""), _domain_stem(str(meta.get("website") or ""))) if len(s) >= 4]
    target_org = str(meta.get("organization") or "")
    website = str(meta.get("website") or "")
    for cand in list(dict.fromkeys(slugs)):
        try:
            ashby_data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{cand}?includeCompensation=true")
            org_name = str(((ashby_data.get("organization") or {}).get("name") if isinstance(ashby_data, dict) else "") or "")
            if org_name and not _board_matches_company(org_name, target_org, website):
                ashby_jobs = []
            else:
                ashby_jobs = fetch_ashby_india({**meta, "slug": cand}, fetch_json=lambda _u, _d=ashby_data: _d)
            if ashby_jobs:
                return "Ashby (Auto)", f"https://jobs.ashbyhq.com/{cand}", ashby_jobs
        except Exception:
            pass

        try:
            gh_meta = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{cand}")
            gh_name = str((gh_meta.get("name") if isinstance(gh_meta, dict) else "") or "")
            if gh_name and not _board_matches_company(gh_name, target_org, website):
                gh_jobs = []
            else:
                gh_jobs = fetch_greenhouse_india({**meta, "slug": cand}, fetch_json=fetch_json)
            if gh_jobs:
                return "Greenhouse (Auto)", f"https://boards.greenhouse.io/{cand}", gh_jobs
        except Exception:
            pass

        try:
            lv_jobs = fetch_lever_india({**meta, "slug": cand}, fetch_json=fetch_json)
            if lv_jobs:
                return "Lever (Auto)", f"https://jobs.lever.co/{cand}", lv_jobs
        except Exception:
            pass
    return "", "", []


def fetch_yc_india(cfg: dict[str, Any], fetch_json: Any = _fetch_json) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    if not cfg.get("enabled", True):
        return [], []
    all_yc = fetch_json(cfg["hiring_url"])
    yc_in = [
        c for c in (all_yc if isinstance(all_yc, list) else [])
        if any("india" in str(x).lower() for x in (c.get("regions") or []) + [c.get("all_locations", "")])
    ]
    yc_in.sort(key=lambda c: int(c.get("launched_at") or 0), reverse=True)
    probe_targets = yc_in[: int(cfg.get("probe_limit", 55))]

    jobs: list[dict[str, str]] = []
    discovered: dict[str, tuple[str, str]] = {}

    def _run(c: dict[str, Any]):
        slug = str(c.get("slug") or "")
        city, _ = infer_indian_city(str(c.get("all_locations") or "Bengaluru"))
        ts_val = int(c.get("team_size") or 0)
        is_scaleup = ts_val > 100 or str(c.get("stage") or "").lower() == "growth"
        meta = {
            "slug": slug,
            "organization": c.get("name") or slug,
            "vc_backers": "Y Combinator India",
            "ecosystem": "Scaleup / YC Alumni" if is_scaleup else "YC India",
            "stage": "Unicorn / Scaleup" if is_scaleup else (c.get("stage") or "Seed"),
            "batch": c.get("batch") or "YC India",
            "team_size": ts_val or (500 if is_scaleup else 0),
            "city": city,
            "website": c.get("website") or "",
        }
        ats, curl, found = _probe_india_ats(meta, fetch_json)
        return slug, ats, curl, found

    with ThreadPoolExecutor(max_workers=14) as pool:
        for slug, ats, curl, found in pool.map(_run, probe_targets):
            if found:
                discovered[slug] = (ats, curl)
                jobs.extend(found)

    directory: list[dict[str, Any]] = []
    for c in yc_in:
        slug = str(c.get("slug") or "")
        website = str(c.get("website") or "").strip()
        yc_url = str(c.get("url") or f"https://www.ycombinator.com/companies/{slug}").strip()
        city, _ = infer_indian_city(str(c.get("all_locations") or ""))
        ts_val = int(c.get("team_size") or 0)
        raw_stage = str(c.get("stage") or "").strip()
        is_scaleup = raw_stage.lower() in ("growth", "public")
        ats, career = discovered.get(slug, ("YC Work at a Startup", f"{yc_url}#jobs"))
        directory.append(
            {
                "Company": str(c.get("name") or slug),
                "Ecosystem": "Scaleup / YC Alumni" if is_scaleup else "YC India",
                "Batch / Round": str(c.get("batch") or "YC India"),
                "Stage": "Unicorn / Scaleup" if is_scaleup else (raw_stage or "Seed"),
                "VC Backers": "Y Combinator",
                "Team Size": str(ts_val) if ts_val else "N/A",
                "Size Tier": classify_size_tier(ts_val),
                "City Hub": city,
                "Industry": ", ".join((c.get("industries") or [])[:2]) or "Tech / AI",
                "One-Liner": str(c.get("one_liner") or "")[:160],
                "ATS Source": ats,
                "Website": website if website.startswith(("http://", "https://")) else yc_url,
                "Career Link": career,
            }
        )
    return directory, jobs


def extract_funding_meta(title: str) -> tuple[str, str, str]:
    clean_t = re.sub(r"^(?:Exclusive|Decoding|Update|Report)\s*:\s*", "", (title or "").strip(), flags=re.I)
    hint_m = _COMPANY_HINT_RE.match(clean_t)
    amt_m = _AMOUNT_RE.search(clean_t)
    stg_m = _STAGE_RE.search(clean_t)
    hint = hint_m.group(1).strip() if hint_m else ""
    if hint.lower() in ("from", "this week", "indian startups", "funding"):
        hint = ""
    amt = re.sub(r"\s+", "", amt_m.group(1)) if amt_m else ""
    stg = stg_m.group(1).title() if stg_m else ""
    if stg == "Ipo":
        stg = "IPO"
    return hint, amt, stg


def classify_funding_signal(
    title: str,
    desc: str = "",
    cats: list[str] | None = None,
    company: str = "",
    amount: str = "",
    round_stage: str = "",
) -> dict[str, Any]:
    """Predict next developments, likely open roles & prep focus from Indian funding news."""
    low = f"{title} {desc} {' '.join(cats or [])}".lower()
    is_roundup = "this week" in low or "weekly funding" in low or "roundup" in low

    if is_roundup:
        return {
            "event_type": "Weekly Digest",
            "risk_signal": "Market Digest",
            "sector": "Ecosystem Macro",
            "predicted_roles": ["Track Newly Funded Cos.", "Check Direct Careers"],
            "prep_focus": "Review newly funded startups inside the weekly roundup and check their direct career pages.",
            "hiring_window": "Weekly Macro Signal",
        }

    if any(k in low for k in ("public company", "ipo", "drhp", "listing")):
        event_type, risk_signal = "IPO / Public Track", "Liquidity Signal"
    elif "esop buyback" in low or "buyback" in low:
        event_type, risk_signal = "ESOP Buyback", "Liquidity Signal"
    elif any(k in low for k in ("acquires", "acquisition", "merger")):
        event_type, risk_signal = "Acquisition", "M&A Integration"
    elif re.search(r"\b(fy\d{2}|revenue|income|profit|losses)\b", low) and not re.search(r"\b(raises?|secures?|closes?|seed|series)\b", low):
        event_type, risk_signal = "Revenue / Update", "Company Update"
    elif re.search(r"\b(raises?|raised|secures?|secured|closes?|seed|series)\b", low):
        event_type, risk_signal = "Funding Round", "Positive / Capital"
    else:
        event_type, risk_signal = "Ecosystem News", "News Update (Unverified)"

    if re.search(r"\b(aero\w*|drone\w*|space|defence|defense|robotics|ev|battery)\b", low):
        sector = "Aero / EV / Hardware"
    elif re.search(r"\b(retail|jewel\w*|fashion|d2c|skincare|beauty|snack\w*|food|consumer)\b", low):
        sector = "D2C / Retail"
    elif re.search(r"\b(ai|llm|agentic|genai|machine learning|saas|cloud)\b", low):
        sector = "AI / SaaS"
    elif re.search(r"\b(fintech|lending|credit|nbfc|payments|upi|bank\w*|wealth|insur\w*)\b", low):
        sector = "Fintech / Lending"
    elif re.search(r"\b(health\w*|ortho\w*|clinic\w*|hospital\w*|medtech|pharma\w*|bio\w*)\b", low):
        sector = "HealthTech / MedTech"
    elif re.search(r"\b(mobility|yatri|logistics|transport\w*|cab|auto)\b", low):
        sector = "Mobility / Logistics"
    else:
        sector = "Indian Tech Startup"

    stg_low = (round_stage or "").lower()
    if event_type == "Ecosystem News":
        roles = ["Check Direct Careers", "Verify Company Updates"]
        window = "General Ecosystem News"
        prep = "Read the primary source article for context before reaching out."
    elif event_type == "IPO / Public Track":
        roles = ["Finance Controller", "Compliance / Legal", "Security / SOC2", "Staff Platform Infra"]
        window = "Pre-IPO Governance Track"
        prep = "Expect mature engineering bars, compliance audits & possible near-term ESOP liquidity windows."
    elif "retail" in low or "offline" in low or "store" in low:
        roles = ["Retail Expansion Mgr", "Marketplace Ops", "Supply Chain", "Store Analytics"]
        window = "Omnichannel / Retail Expansion"
        prep = "Prep D2C inventory turns, city expansion playbooks, quick-commerce & omnichannel ops metrics."
    elif sector == "Aero / EV / Hardware":
        roles = ["Embedded / Firmware", "Controls / Robotics", "Mechanical / CAD", "Test Systems Eng"]
        window = "Hardware / DeepTech Round"
        prep = "Showcase hardware/firmware telemetry projects, simulation benchmarks & real-world testing proof."
    elif sector == "Fintech / Lending":
        roles = ["Backend Payments / Core", "Credit Risk & Data", "Collections Tech", "RBI Compliance"]
        window = "Series / Growth Fintech Round" if "series" in stg_low else "Early Fintech Round"
        prep = "Prepare Account Aggregator, UPI/NPCI rails, underwriting data models & RBI compliance basics."
    elif "seed" in stg_low or (company and "cr" in amount.lower() and not any(x in stg_low for x in ("series b", "series c", "ipo"))):
        roles = ["Founding Engineer", "Full-Stack Builder", "Founder's Office", "First GTM Hire"]
        window = "Early / Seed Round (Check Direct Careers)"
        prep = "Early-stage leverage: ship a quick product critique or PoC Loom/GitHub PR straight to the founders."
    else:
        roles = ["Senior Backend / Infra", "AI / Data Engineer", "Product Manager", "Growth / GTM Lead"]
        window = "Series A / Growth Round"
        prep = f"Prepare scalable system architecture & measurable 0-to-1 growth outcomes tailored to {company or sector}."

    return {
        "event_type": event_type,
        "risk_signal": risk_signal,
        "sector": sector,
        "predicted_roles": roles,
        "prep_focus": prep,
        "hiring_window": window,
    }


def fetch_india_funding_rss(feeds: list[dict[str, str]], fetch_text: Any = _fetch_text) -> list[dict[str, Any]]:
    articles: list[dict[str, Any]] = []
    for feed in feeds:
        try:
            root = ET.fromstring(fetch_text(feed["url"]))
        except Exception:
            continue
        for item in root.findall(".//item")[:20]:
            title = html.unescape((item.findtext("title") or "").strip())
            link = (item.findtext("link") or "").strip()
            pub = (item.findtext("pubDate") or "").strip()
            desc = _strip_html(item.findtext("description") or "")[:400]
            cats = [html.unescape(str(c.text or "")).strip() for c in item.findall("category") if (c.text or "").strip()]
            combined = f"{title} {desc}"
            if not title or not link.startswith(("http://", "https://")) or not _FUNDING_RE.search(combined):
                continue
            hint, amt, stg = extract_funding_meta(title)
            pred = classify_funding_signal(title, desc, cats, company=hint, amount=amt, round_stage=stg)
            articles.append(
                {
                    "source": feed["name"],
                    "company_hint": hint,
                    "amount_label": amt,
                    "round_stage": stg,
                    "title": title,
                    "summary": desc[:220],
                    "link": link,
                    "published": pub[:22],
                    "ats_status": "Pre-ATS Cold-Pitch Window" if hint else "Market Signal",
                    **pred,
                }
            )
    return articles[:50]


def compute_funding_patterns(funding_news: list[dict[str, Any]], startups: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate live Indian funding signals into sector patterns & proactive candidate playbooks."""
    deals = [n for n in funding_news if n.get("event_type") != "Weekly Digest"]
    event_counts = dict(Counter(n.get("event_type") or "Funding Round" for n in deals))
    sector_groups: dict[str, list[dict[str, Any]]] = {}
    for n in deals:
        sec = n.get("sector") or "Indian Tech Startup"
        sector_groups.setdefault(sec, []).append(n)

    sector_patterns: list[dict[str, Any]] = []
    for sec, items in sorted(sector_groups.items(), key=lambda kv: len(kv[1]), reverse=True):
        roles: list[str] = []
        companies: list[str] = []
        amounts: list[str] = []
        for it in items:
            for r in it.get("predicted_roles") or []:
                if r not in roles:
                    roles.append(r)
            if it.get("company_hint") and it["company_hint"] not in companies:
                companies.append(it["company_hint"])
            if it.get("amount_label") and it["amount_label"] not in amounts:
                amounts.append(it["amount_label"])
        sector_patterns.append(
            {
                "sector": sec,
                "signal_count": len(items),
                "companies": companies[:5],
                "amounts": amounts[:4],
                "top_roles": roles[:4],
                "prep_focus": items[0].get("prep_focus") or "",
            }
        )

    pre_ats_cnt = sum(1 for n in deals if n.get("company_hint") and "Pre-ATS" in str(n.get("ats_status") or ""))
    ipo_cnt = sum(1 for n in deals if n.get("event_type") in ("IPO / Public Track", "ESOP Buyback"))
    caution_cnt = sum(1 for n in deals if n.get("event_type") == "Layoff / Caution")
    seed_cnt = sum(1 for n in deals if "seed" in str(n.get("round_stage") or "").lower() or "cr" in str(n.get("amount_label") or "").lower())

    insights: list[dict[str, str]] = []
    if sector_patterns:
        top = sector_patterns[0]
        insights.append(
            {
                "title": f"Top Signal Wave: {top['sector']} ({top['signal_count']} recent stories)",
                "tag": "Sector Trend",
                "tone": "green",
                "detail": f"Expected next demand: {', '.join(top['top_roles'][:3])}. Prep angle: {top['prep_focus']}",
            }
        )
    insights.append(
        {
            "title": f"Pre-ATS Cold-Pitch Window: {pre_ats_cnt} Newly Active Startups",
            "tag": "Early Mover",
            "tone": "saffron",
            "detail": f"Including {seed_cnt} Rupee/Seed stage signals — founders typically take 2–6 weeks before publishing ATS roles. Pitch directly in Week 1.",
        }
    )
    insights.append(
        {
            "title": f"Liquidity & Risk Split: {ipo_cnt} IPO/Buyback vs {caution_cnt} Caution Alerts",
            "tag": "Risk Radar",
            "tone": "found" if ipo_cnt >= caution_cnt else "red",
            "detail": "Pre-IPO conversions drive Finance, Legal, SOC2 Security & Staff Infra hiring with cleaner ESOP liquidity; always verify runway on caution-flagged cos.",
        }
    )
    insights.append(
        {
            "title": f"Tracked Cohort Pipeline: {len(startups)} Startups Mapped",
            "tag": "Ecosystem Map",
            "tone": "ai",
            "detail": "Cross-reference Pitch Shows (Shark Tank, WTFund, BKSF, PTGR), Zerodha Rainmatter & YC India with fresh funding news before competing on Naukri.",
        }
    )

    return {
        "total_signals": len(deals),
        "pre_ats_window_count": pre_ats_cnt,
        "ipo_liquidity_count": ipo_cnt,
        "caution_count": caution_cnt,
        "event_counts": event_counts,
        "sector_patterns": sector_patterns[:6],
        "insights": insights,
    }


def sync_india_startups(sources_path: Path, fetch_json: Any = _fetch_json, fetch_text: Any = _fetch_text) -> dict[str, Any]:
    cfg = json.loads(sources_path.read_text(encoding="utf-8"))
    jobs: list[dict[str, str]] = []
    curated_dir: list[dict[str, Any]] = []
    warnings: list[str] = []

    board_specs = [
        * [("Ashby", fetch_ashby_india, b) for b in cfg.get("ashby_boards", [])],
        * [("Greenhouse", fetch_greenhouse_india, b) for b in cfg.get("greenhouse_boards", [])],
        * [("Lever", fetch_lever_india, b) for b in cfg.get("lever_boards", [])],
        * [("Workable", fetch_workable_india, b) for b in cfg.get("workable_boards", [])],
        * [("Recruitee", fetch_recruitee_india, b) for b in cfg.get("recruitee_boards", [])],
        * [("SmartRecruiters", fetch_smartrecruiters_india, b) for b in cfg.get("smartrecruiters_boards", [])],
        * [("Rippling", fetch_rippling_india, b) for b in cfg.get("rippling_boards", [])],
        * [("Pinpoint", fetch_pinpoint_india, b) for b in cfg.get("pinpoint_boards", [])],
    ]
    keka_specs = [("Keka", fetch_keka_india, b) for b in cfg.get("keka_boards", [])]
    jsonld_specs = [("JSON-LD Careers", fetch_jsonld_careers, b) for b in cfg.get("jsonld_boards", [])]
    for ats, _, b in [*board_specs, *keka_specs, *jsonld_specs]:
        slug = str(b.get("slug") or "")
        if ats == "Ashby":
            d_url = f"https://jobs.ashbyhq.com/{slug}"
        elif ats == "Greenhouse":
            d_url = f"https://boards.greenhouse.io/{slug}"
        elif ats == "Lever":
            d_url = f"https://jobs.lever.co/{slug}"
        elif ats == "Workable":
            d_url = f"https://apply.workable.com/{slug}/"
        elif ats == "Recruitee":
            d_url = f"https://{slug}.recruitee.com/"
        elif ats == "SmartRecruiters":
            d_url = f"https://careers.smartrecruiters.com/{slug}"
        elif ats == "Rippling":
            d_url = f"https://ats.rippling.com/{slug}/jobs"
        elif ats == "Pinpoint":
            d_url = f"https://{slug}.pinpointhq.com/"
        elif ats == "JSON-LD Careers":
            d_url = str(b.get("career_url") or b.get("url") or "")
        else:
            d_url = f"https://{slug}.keka.com/careers/"
        curated_dir.append(
            {
                "Company": b["organization"],
                "Ecosystem": b.get("ecosystem") or "VC Backed",
                "Batch / Round": b.get("batch") or b.get("stage") or "Seed",
                "Stage": b.get("stage") or "Seed",
                "VC Backers": b.get("vc_backers") or "Indian VC",
                "Team Size": str(b.get("team_size") or "N/A"),
                "Size Tier": classify_size_tier(b.get("team_size")),
                "City Hub": b.get("city") or "Bengaluru",
                "Industry": b.get("industry") or "AI / Fintech / SaaS",
                "One-Liner": b.get("one_liner") or "",
                "ATS Source": ats,
                "Website": b.get("website") or "",
                "Career Link": d_url,
            }
        )

    for cs in cfg.get("curated_startups", []):
        curated_dir.append(
            {
                "Company": cs["organization"],
                "Ecosystem": cs.get("ecosystem") or "Shark Tank India",
                "Batch / Round": cs.get("batch") or "Seed",
                "Stage": cs.get("stage") or "Growth",
                "VC Backers": cs.get("vc_backers") or "Sharks / Indian VC",
                "Team Size": str(cs.get("team_size") or "N/A"),
                "Size Tier": classify_size_tier(cs.get("team_size")),
                "City Hub": cs.get("city") or "Delhi NCR",
                "Industry": cs.get("industry") or "D2C / Tech",
                "One-Liner": cs.get("one_liner") or "",
                "ATS Source": "Direct Careers",
                "Website": cs.get("website") or "",
                "Career Link": cs.get("career_url") or cs.get("website") or "",
            }
        )

    board_health: dict[str, Any] = {"ok": 0, "empty": 0, "failed": []}
    with ThreadPoolExecutor(max_workers=12) as pool:
        futs = {pool.submit(fn, b, fetch_json=fetch_json): f"{ats}:{b['slug']}" for ats, fn, b in board_specs}
        for ats, fn, b in keka_specs:
            futs[pool.submit(fn, b, fetch_json=fetch_json, fetch_text=fetch_text)] = f"{ats}:{b['slug']}"
        for ats, fn, b in jsonld_specs:
            futs[pool.submit(fn, b, fetch_text=fetch_text)] = f"{ats}:{b.get('organization', b.get('url', ''))}"
        for fut, tag in futs.items():
            try:
                found_rows = fut.result()
                jobs.extend(found_rows)
                if found_rows:
                    board_health["ok"] += 1
                else:
                    board_health["empty"] += 1
            except Exception as exc:
                warnings.append(f"{tag}: {exc}")
                board_health["failed"].append({"board": tag, "error": str(exc)})

    try:
        yc_dir, yc_jobs = fetch_yc_india(cfg.get("yc_india") or {}, fetch_json=fetch_json)
        jobs.extend(yc_jobs)
    except Exception as exc:
        yc_dir = []
        warnings.append(f"yc_india: {exc}")

    try:
        rm_dir = fetch_rainmatter_portfolio(cfg.get("rainmatter") or {}, fetch_text=fetch_text)
    except Exception as exc:
        rm_dir = []
        warnings.append(f"rainmatter: {exc}")

    for vb in cfg.get("vc_boards", []):
        vname = str(vb.get("vc_name") or vb.get("url") or "vc_board")
        try:
            vjobs = fetch_getro_vc_india(vb, fetch_text=fetch_text)
            jobs.extend(vjobs)
            if vjobs:
                board_health["ok"] += 1
            else:
                board_health["empty"] += 1
        except Exception as exc:
            warnings.append(f"VC:{vname}: {exc}")
            board_health["failed"].append({"board": f"VC:{vname}", "error": str(exc)})

    funding_news = fetch_india_funding_rss(cfg.get("funding_rss") or [], fetch_text=fetch_text)

    known_names = {d["Company"].strip().lower() for d in [*curated_dir, *yc_dir]}
    news_targets: dict[str, dict[str, Any]] = {}
    for item in funding_news:
        hint = str(item.get("company_hint") or "").strip()
        if not hint or hint.lower() in known_names or hint.lower() in news_targets:
            continue
        if item.get("event_type") in ("Weekly Digest", "Layoff / Caution"):
            continue
        news_targets[hint.lower()] = item
        if len(news_targets) >= 15:
            break

    watched_dir: list[dict[str, Any]] = []
    if news_targets:
        def _watch(it: dict[str, Any]):
            comp = str(it["company_hint"])
            slug = re.sub(r"[^a-z0-9]+", "", comp.lower())
            hslug = re.sub(r"[^a-z0-9]+", "-", comp.lower()).strip("-")
            meta = {
                "slug": slug or hslug,
                "organization": comp,
                "vc_backers": f"In News ({it.get('source', 'India RSS')})",
                "ecosystem": "Funding Watch",
                "stage": it.get("round_stage") or "Seed / Growth",
                "batch": f"{it.get('amount_label') or 'Funded'} {it.get('round_stage') or ''}".strip(),
                "team_size": 0,
                "city": "",
                "website": "",
            }
            ats, burl, found = _probe_india_ats(meta, fetch_json)
            if not found and hslug and hslug != slug:
                ats, burl, found = _probe_india_ats({**meta, "slug": hslug}, fetch_json)
            return comp.lower(), ats, burl, found, meta

        with ThreadPoolExecutor(max_workers=10) as pool:
            for ckey, ats, burl, found, meta in pool.map(_watch, news_targets.values()):
                if found:
                    jobs.extend(found)
                    news_targets[ckey]["ats_status"] = f"Live ({ats}: {len(found)} roles)"
                    watched_dir.append(
                        {
                            "Company": meta["organization"],
                            "Ecosystem": "Funding Watch",
                            "Batch / Round": meta["batch"] or "Recently Funded",
                            "Stage": meta["stage"],
                            "VC Backers": meta["vc_backers"],
                            "Team Size": "N/A",
                            "Size Tier": "Seed / Early",
                            "City Hub": meta["city"],
                            "Industry": news_targets[ckey].get("sector") or "Indian Tech",
                            "One-Liner": news_targets[ckey].get("title") or "",
                            "ATS Source": ats,
                            "Website": meta["website"],
                            "Career Link": burl,
                        }
                    )

    seen_jobs: set[str] = set()
    dedup_jobs: list[dict[str, str]] = []
    for j in jobs:
        lk = j["Application Link"].strip().rstrip("/").lower()
        if lk in seen_jobs:
            continue
        seen_jobs.add(lk)
        dedup_jobs.append(j)
    dedup_jobs.sort(
        key=lambda x: (
            1 if x.get("Posted Date", "unknown") != "unknown" else 0,
            x.get("Posted Date", "") if x.get("Posted Date", "unknown") != "unknown" else "",
            1 if is_effective_founding(x) else 0,
        ),
        reverse=True,
    )
    per_company: Counter[str] = Counter()
    capped_jobs: list[dict[str, str]] = []
    for j in dedup_jobs:
        ck = j["Company"].strip().lower()
        if per_company[ck] >= MAX_JOBS_PER_COMPANY:
            continue
        per_company[ck] += 1
        capped_jobs.append(j)
    dedup_jobs = capped_jobs

    seen_orgs: set[str] = set()
    merged_dir: list[dict[str, Any]] = []
    for d in [*curated_dir, *watched_dir, *yc_dir, *rm_dir]:
        key = d["Company"].strip().lower()
        if key in seen_orgs:
            continue
        seen_orgs.add(key)
        merged_dir.append(d)

    funding_patterns = compute_funding_patterns(funding_news, merged_dir)

    return {
        "startups": merged_dir,
        "jobs": dedup_jobs,
        "funding_news": funding_news,
        "funding_patterns": funding_patterns,
        "board_health": board_health,
        "warnings": warnings,
    }
