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
- **Last Auto-Sync:** `2026-12-08T09:28:28Z`
- **Tracked Indian Startups:** `152` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **43** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `572` active roles (**69** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`346`), Delhi NCR (`64`), Pune (`35`), India (`34`), Mumbai (`32`)
- **Top Role Tracks:** Generalist / Ops (`145`), GTM & Growth (`110`), Operations & People (`95`), Systems & Infra (`75`), Product & Full-Stack (`64`)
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
| **Sarvam AI** | Software Development Engineer 2 | Delhi NCR (Onsite) | `Product & Full-Stack` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/86ae80f8-b7eb-43a4-afde-fef58e77e23e) |
| **Sarvam AI** | Enterprise Sales Specialist, Document AI | Bengaluru (Onsite) | `GTM & Growth` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/bb8bcab4-3981-4b0b-b03f-100fb3d52c31) |
| **Headout** | Lead Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/e2a14513-97ae-4a57-821e-5e3a052f4b1e) |
| **Headout** | Software Engineer in Test | Bengaluru (Remote) | `Product & Full-Stack` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/575a9f45-486b-4368-a69c-aab596733817) |
| **STAGE (Shark Tank S2)** | Global Workday / HRIS - Analyst - Human Capital | Delhi NCR (Onsite) | `Generalist / Ops` | Shark Tank India (Peyush / Aman / Namita + Blume) | 85 | [Apply](https://www.kkr.com/careers/career-opportunities/post?gh_jid=5978617004) |
| **Groww** | Finance Content Writer - Mutual Funds & Wealth Advisory | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5052631101) |
| **Groww** | Surveillance Associate | Mumbai (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5048922101) |
| **Freshworks** | Advisory Account Manager | Bengaluru (Onsite) | `Operations & People` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000165908179) |
| **Bosch India** | BGSW_2026_React & Python Stack | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165908939) |
| **Bosch India** | IN_RBIN_2WP_Senior System Engineer - Cross domain and Innovation | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165907305) |
| **Bosch India** | Asst Manager- Supply chain Electronics | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165906688) |
| **Bosch India** | In_RBIC_Assistant manager - FLM Electrical | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165905619) |
| **Bosch India** | SAP FSA (FSM) Consultant | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165902940) |
| **Bosch India** | Senior Hardware Design Engineer – Braking Systems | Coimbatore (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165900418) |
| **NielsenIQ India** | Senio Data Engineer | Chennai (Hybrid) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165936379) |
| **NielsenIQ India** | Associate Support Specialist | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165930584) |
| **NielsenIQ India** | Software Engineer (Node.js, Java, Spring Boot) | Chennai (Hybrid) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165914569) |
| **NielsenIQ India** | Data Operations Analyst | Chennai (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165906979) |
| **Swiftkey** | Software Engineer 2 | Hyderabad (Onsite) | `Product & Full-Stack` | Accel Portfolio (Accel) | N/A | [Apply](https://apply.careers.microsoft.com/careers/job/1970393557115393) |
| **Swiftkey** | Technical Support Engineering | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://apply.careers.microsoft.com/careers/job/1970393557109127) |
| **Swiftkey** | CE Field Service Engineer | Mumbai (Onsite) | `Product & Full-Stack` | Accel Portfolio (Accel) | N/A | [Apply](https://apply.careers.microsoft.com/careers/job/1970393557113305) |
| **Swiftkey** | Lease Commissioning Manager | Gujarat (Onsite) | `Generalist / Ops` | Accel Portfolio (Accel) | N/A | [Apply](https://apply.careers.microsoft.com/careers/job/1970393557113364) |
| **STAGE (Shark Tank S2)** | Data Engineer - Vice President | Delhi NCR (Onsite) | `Systems & Infra` | Shark Tank India (Peyush / Aman / Namita + Blume) | 85 | [Apply](https://www.kkr.com/careers/career-opportunities/post?gh_jid=6264873004) |
| **Razorpay** | Associate, Performance Marketing | Bengaluru (Onsite) | `GTM & Growth` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759101005) |
| **Dozee** | Assistant Manager - Production Engineering | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Prime Venture) | 150 | [Apply](https://jobs.lever.co/dozee/a25fbd1f-acce-4881-b610-38ffd2a3cf9a) |
| **Dozee** | Assistant Manager - Quality Control | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Prime Venture) | 150 | [Apply](https://jobs.lever.co/dozee/7e57c323-6bb3-4cac-8f36-6f4e97ac4302) |
| **Dozee** | Senior Associate - Stores | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Prime Venture) | 150 | [Apply](https://jobs.lever.co/dozee/8585fdf8-96f3-4086-9f15-5e38a6378600) |
| **Bosch India** | LOG - Physical Logistics ( Warehousing / Transportations/Logistic Quality /Logistic Cost) | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165742136) |
| **Bosch India** | Technical Developer – SAP Master Data & Integration | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165700990) |
| **Bosch India** | Microsoft Fabric Platform Administrator | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165700455) |

*Showing 30 of 572 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
