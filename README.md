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
- **Last Auto-Sync:** `2026-12-14T12:00:03Z`
- **Tracked Indian Startups:** `151` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **43** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `568` active roles (**66** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`353`), Delhi NCR (`61`), India (`35`), Pune (`34`), Chennai (`29`)
- **Top Role Tracks:** Generalist / Ops (`133`), GTM & Growth (`108`), Operations & People (`97`), Systems & Infra (`81`), Product & Full-Stack (`69`)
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
| **Headout** | Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/12182874-e512-405c-8851-13931a5b4c69) |
| **Razorpay** | Lead Software Development Engineer | Bengaluru (Onsite) | `Product & Full-Stack` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4762060005) |
| **Zscaler India** | Staff Analyst, Business Operations | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5324078007) |
| **Meesho** | Manager / Senior Manager : HRBP | Bengaluru (Onsite) | `Operations & People` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/0770ebb0-71ea-41a4-bbb4-863524e11255) |
| **Freshworks** | Manager - Inside Sales | Bengaluru (Onsite) | `GTM & Growth` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000166877309) |
| **Bosch India** | Advanced C++ Senior Developer | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166922798) |
| **Bosch India** | HRIT_SME_Ban | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166921499) |
| **Bosch India** | HRITApplicationSpecialist_SME_Ban | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166921439) |
| **Bosch India** | Senior Business Accountant- Cash and Bank | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166916945) |
| **Bosch India** | Network Engineer | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166913364) |
| **Bosch India** | Software Engineer_Full_Stack | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166910799) |
| **Bosch India** | Software Engineer_Full_Stack | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166909859) |
| **Bosch India** | IN_RBIC_Senior Engineer_FLM_ChkP/MFO2.1 | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166875770) |
| **NielsenIQ India** | Expert | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166897379) |
| **NielsenIQ India** | Data Scientist (ML models, Python, Statistics) | Pune (Onsite) | `AI / ML & Agents` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166892229) |
| **NielsenIQ India** | Data Engineer | Chennai (Onsite) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166889399) |
| **NielsenIQ India** | Senior Software Engineer - QA (Playwright, Python, BDD Framework, Pluto framework, CI/CD, API testing) | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166884500) |
| **NielsenIQ India** | FP&A Analyst | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166881470) |
| **NielsenIQ India** | Senior Manager, Engineering | Chennai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166870738) |
| **NielsenIQ India** | Market HR Partner | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166870639) |
| **Jodo** | Operations Specialist | Bengaluru (Onsite) | `Operations & People` | Zerodha Rainmatter (Tiger Global / Elevation / Rainmatter) | 90 | [Apply](https://jodo.keka.com/careers/jobdetails/173279) |
| **AssetPlus** | Investment Specialist | Chennai (Onsite) | `Generalist / Ops` | Zerodha Rainmatter (Eight Roads / Rainmatter) | 80 | [Apply](https://assetplus.keka.com/careers/jobdetails/26702) |
| **Scimplify** | Head – Europe Business (P&L Owner) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100421) |
| **3one4 Capital** | Investment Intern | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://jobs.3one4capital.com/companies/3one4-capital-2/jobs/102871037-investment-intern) |
| **3one4 Capital** | Investment Associate | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://jobs.3one4capital.com/companies/3one4-capital-2/jobs/102871036-investment-associate) |
| **3one4 Capital** | Graphic Design Intern - Marketing & Communications | Bengaluru (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://jobs.3one4capital.com/companies/3one4-capital-2/jobs/102871003-graphic-design-intern-marketing-communications) |
| **Zscaler India** | Sr. Staff Software Development Engineer - Go + Microservices | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5312770007) |
| **Bosch India** | Senior Hardware Technical lead | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166830398) |
| **Bosch India** | COM SW Architect | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166830015) |
| **Bosch India** | Embedded software developer | Coimbatore (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166829990) |

*Showing 30 of 568 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
