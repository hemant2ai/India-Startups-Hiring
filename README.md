# India Startups Hiring — Seed, Series A, YC India & Shark Tank Radar

![India Startups Hiring Banner](assets/india_banner.svg)

<div align="center">

[![Launch Live India Web Portal](https://img.shields.io/badge/LAUNCH%20LIVE%20PORTAL-India%20Startups%20Dashboard-ea580c?style=for-the-badge&logo=googlechrome&logoColor=white)](https://hemant2ai.github.io/India-Startups-Hiring/)
[![Shark Tank India Cos.](https://img.shields.io/badge/Filter-Shark%20Tank%20India-f59e0b?style=for-the-badge)](https://hemant2ai.github.io/India-Startups-Hiring/?tab=startups)
[![Founding Builders <= 15](https://img.shields.io/badge/Founding%20Builders-Lean%20Teams-a855f7?style=for-the-badge)](https://hemant2ai.github.io/India-Startups-Hiring/?chip=founding)
[![RSS 2.0 Feed](https://img.shields.io/badge/RSS%202.0-India%20Startup%20Alerts-22c55e?style=for-the-badge)](assets/feed.xml)

> **Looking for Global / US / EU YC Startups?** Check sister repo **[Freshly-Funded-Startups-Hiring](https://hemant2ai.github.io/Freshly-Funded-Startups-Hiring/)** • Internships: **[India-Internships-Hub](https://hemant2ai.github.io/India-Internships-Hub/)**

</div>

Stop drowning in Naukri/LinkedIn spam. **India Startups Hiring** tracks **Indian startups (Seed to Growth)** backed by **Peak XV Surge, Accel, Lightspeed, Z47 (Matrix), Elevation, Blume, YC India, and Zerodha Rainmatter** alongside **Shark Tank India** consumer/tech brands and select **India Tech GCCs** — auto-updated every **6 hours** with Seed/Series A and Experience filters.

---

## Live Snapshot

<!-- INDIA_STATS:START -->
- **Last Auto-Sync:** `2026-12-02T13:40:52Z`
- **Tracked Indian Startups:** `150` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **45** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `481` active roles (**96** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`302`), Delhi NCR (`52`), India (`33`), Mumbai (`32`), Chennai (`22`)
- **Top Role Tracks:** Generalist / Ops (`117`), GTM & Growth (`87`), Systems & Infra (`77`), Operations & People (`71`), Product & Full-Stack (`53`)
<!-- INDIA_STATS:END -->

---

## Built Specifically for Indian Startup Candidates
1. **Live Indian ATS Feeds (`sync_india_startups.py`):** Syncs open roles directly from **Ashby, Greenhouse, Lever & Keka** across **Sarvam AI, Composio, Cardboard, Bolna AI, Smallest.ai, Plane, SigNoz, Bureau, TrueFoundry, Snitch, Slurrp Farm, TartanHQ, FamPay, CRED, Meesho, Razorpay, Groww** plus auto-probing all **YC India** companies and **Zerodha Rainmatter**.
2. **`New < 48h` & Hiring Velocity Tracking (`data/history.json`):** Highlights newly added roles (`NEW`) and startups ramping up headcount (`Hiring Spike`) so candidates apply first instead of chasing months-old postings.
3. **Pitch Shows & Seed Cohorts Directory:** Dedicated filters for **Shark Tank India**, **WTFund (≤25 Founders)**, **Bharat Ke Super Founders**, **Pitch To Get Rich**, **Zerodha Rainmatter**, and **YC India**.
4. **Funding News & Sector Signals (`Entrackr`, `Inc42`, `YourStory`):** Aggregates live Indian funding news into sector summaries, `IPO / ESOP Liquidity` tracks, and general ecosystem updates (for research only; always verify primary company sources).
5. **INR CTC In-Hand & Indian ESOP Trap Auditor (`index.html` Tab 4):** Exposes **`10/20/30/40` backloaded vesting cliffs**, **90-day post-exit exercise lock-ins**, and true monthly cash take-home.
6. **Soft-404 Cleaned (`link_checker.py`):** Catches blank Keka shells (`TenantNotFound.html`), dead Freshteam domains, and Zoho error pages that return false HTTP 200s.

---

## How to Use (4-Step Playbook)
1. **Morning Filter (Tab 1):** Click **`New < 48h`**, **`Seed & Series A Only`**, **`Founding Builders (≤15)`**, or **`Shark Tank & D2C Ops`** to eliminate 1,000+ employee scaleup spam.
2. **Spot Capital Waves Early (Tab 3):** Open **Funding Patterns & Role Predictor** (`?tab=news`) to see which sectors are raising (`Aero / EV`, `Fintech`, `D2C Retail`), what roles open next, and what PoC project to build before JDs go live.
3. **Send Proof-of-Work Cold Pitches (Tab 3 → Tab 5):** Click **`Prep & Pitch ↗`** or **`Find Founders ↗`** to auto-draft a founder pitch tailored to that round, or pick an **`OSS PR Backdoor`** startup to land a GitHub PR first.
4. **Audit Before Signing (Tab 4):** Plug fixed base, variable, and 4-year ESOPs into the **ESOP Trap Auditor** (`?tab=esop`) to verify Year-1 liquidity and exercise traps.

---

## Quick Start
- **Web Portal:** [https://hemant2ai.github.io/India-Startups-Hiring/](https://hemant2ai.github.io/India-Startups-Hiring/)
- **CLI Commands:**
  ```bash
  # Sync live Indian ATS boards, YC India & Funding RSS
  python updater.py

  # Find Founding Builders or Bengaluru roles
  python filter.py --city Bengaluru --role AI
  python filter.py --founding-builder

  # Run unit tests
  python -m unittest discover -s tests -v
  ```

---

## Latest Indian Startup Openings (Auto-Updated)

<!-- INDIA_TABLE:START -->
| Startup | Role | City / Mode | Track | Ecosystem / Backers | Team | Apply |
|---|---|---|---|---|---:|---|
| **Sarvam AI** | SDE3 - AI & Application Security | Bengaluru (Onsite) | `AI / ML & Agents` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/327d0c5d-b58f-4ed3-8df7-555b7ee39a91) |
| **Sarvam AI** | SDE3, GRC | Bengaluru (Onsite) | `Product & Full-Stack` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/b0ece9d4-b18a-4847-aa25-7b7b05982961) |
| **Sarvam AI** | Staff Engineer, Security Architecture | Bengaluru (Onsite) | `Systems & Infra` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/15f54391-eff9-4775-9846-76449ec615b4) |
| **Sarvam AI** | SDE2, IT Security | Bengaluru (Onsite) | `Systems & Infra` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/717a3d3c-29b0-4d3e-b8f3-6cec938c0c87) |
| **STAGE (Shark Tank S2)** | Fund Controller - Credit Fund Controllership - Associate | Delhi NCR (Onsite) | `Operations & People` | Shark Tank India (Peyush / Aman / Namita + Blume) | 85 | [Apply](https://www.kkr.com/careers/career-opportunities/post?gh_jid=6275183004) |
| **Razorpay** | Analyst, Business Operations | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759109005) |
| **Razorpay** | Senior Associate, Emerging Business | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759910005) |
| **Razorpay** | Senior Associate, Emerging Business | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759467005) |
| **Zscaler India** | Customer Support Associate I | Bengaluru (Onsite) | `GTM & Growth` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5263575007) |
| **Meesho** | Trainee - Recruitment Coordinator | Bengaluru (Onsite) | `Operations & People` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/4699e2bb-8067-46dd-8be7-e8f94e5b476c) |
| **Bosch India** | 2026/03: HW Developer (PS-DC Projects) | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164776278) |
| **Bosch India** | Strategy Lead | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164739915) |
| **Bosch India** | End User Computing Expert | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164729789) |
| **Bosch India** | Senior Hyper Automation (RPA, AI, ML) Developer/Engineer | Bengaluru (Onsite) | `AI / ML & Agents` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164729109) |
| **Bosch India** | Senior Mechanical Design Engineer - Steering Systems | Coimbatore (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164726049) |
| **Bosch India** | IN_RBAI_Mechanical Process expert _Mechanical Process (Final Assembly) | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164723119) |
| **Bosch India** | Process Associate | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164722249) |
| **Bosch India** | SO_Cloud_Devops_Engineer_SME_2026 | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164718928) |
| **Bosch India** | Quality management methods | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164717239) |
| **Bosch India** | Senior Storage Engineer (NetApp Specialist) | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164671256) |
| **NielsenIQ India** | Principal Data Operations Analyst - IV | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164787269) |
| **NielsenIQ India** | Research Associate | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164776070) |
| **NielsenIQ India** | Senior Research Executive - CS Industry Insights | Mumbai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164775800) |
| **NielsenIQ India** | Senior Research Executive | Mumbai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164775389) |
| **NielsenIQ India** | Charting Associate | Delhi NCR (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164759111) |
| **NielsenIQ India** | Senior Coding Specialist | Delhi NCR (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164742989) |
| **NielsenIQ India** | Translation Coordinator Specialist (Night Shift) | Delhi NCR (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164742749) |
| **NielsenIQ India** | Senior Site Reliability Engineer | Chennai (Onsite) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164734229) |
| **NielsenIQ India** | Software Engineer - Fullstack (Java AND React) | Pune (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164726999) |
| **NielsenIQ India** | Senior Software Test Engineer (Java, Selenium/ Playwright) | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000164723729) |

*Showing 30 of 481 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
