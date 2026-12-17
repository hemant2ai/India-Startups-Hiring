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
- **Last Auto-Sync:** `2026-12-17T04:19:42Z`
- **Tracked Indian Startups:** `150` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **42** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `571` active roles (**84** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`349`), Delhi NCR (`64`), India (`38`), Pune (`33`), Chennai (`30`)
- **Top Role Tracks:** Generalist / Ops (`143`), GTM & Growth (`112`), Operations & People (`91`), Systems & Infra (`75`), Product & Full-Stack (`71`)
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
| **Bolna AI** | AI Deployment Strategist | Bengaluru (Onsite) | `GTM & Growth` | YC India (Y Combinator) | 21 | [Apply](https://jobs.ashbyhq.com/bolna/9bb3cd78-9f8d-4fd9-bd83-22bbcf9c3ba6) |
| **SigNoz** | Content Marketer | India (Onsite) | `GTM & Growth` | YC India (Y Combinator / Nexus) | 45 | [Apply](https://jobs.ashbyhq.com/SigNoz/8ea1418c-4ece-47b8-aa6f-855c9539e2b1) |
| **Groww** | Associate - Enterprise Risk Management | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5079986101) |
| **Razorpay** | Product Manager II | Bengaluru (Onsite) | `Product Management` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759465005) |
| **Freshworks** | Lead - Business Analyst | Chennai (Onsite) | `Systems & Infra` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000167468489) |
| **Freshworks** | Manager - Inside Sales (North America) | Bengaluru (Onsite) | `GTM & Growth` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000167436040) |
| **Freshworks** | Senior Manager - Advisory Account Management (North America) | Bengaluru (Onsite) | `Operations & People` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000167427269) |
| **Bosch India** | Mech Design Engineer (Specialist)- Machine Building, Station Design & Industrial Conveyors | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167435188) |
| **Bosch India** | ITS_Associate_IT Support | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167363699) |
| **Bosch India** | iOS Developer_EPT | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167360549) |
| **Bosch India** | Android Mobile App Developer_EPT | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167360509) |
| **Bosch India** | Senior Mobile APP (IOS/AOS) Developer_ECT2 | Coimbatore (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167360469) |
| **Bosch India** | EBH1_Embedded Testing_5 to 7Y_NaOS-Prj-New | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359550) |
| **Bosch India** | ECT2_Embedded-IoT-TestEngineer_Kadi | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167360219) |
| **Bosch India** | ECT2_TestAutomation_8+years_ | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359949) |
| **Bosch India** | AWS DevOps Support for BHC APAC - HC | Coimbatore (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359649) |
| **Bosch India** | Business_Development_Specialist_ECT3 | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359479) |
| **Bosch India** | SW_TypeScript_NodeJS_Developer_ECT | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359359) |
| **Bosch India** | PMO Support_EDC1 | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167359309) |
| **Bosch India** | IN_RBIC_Sr. Engr/ Asst. Manager_ChkP/LOP1.1 | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167358439) |
| **Bosch India** | Business Partner - Finance (Sales-Independent Aftermarket) - Assistant Manager | Mumbai (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167357019) |
| **NielsenIQ India** | Software Engineer - Oracle PL/SQL | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167447129) |
| **NielsenIQ India** | Senior Research Specialist (Night Shift) (Market Research) | Delhi NCR (Hybrid) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167422156) |
| **NielsenIQ India** | Manager, Engineering | Chennai (Hybrid) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167404330) |
| **Scimplify** | AR&D-Sample Management Trainee | Unspecified (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100704) |
| **Scimplify** | AR&D - Method Development & Analysis | Unspecified (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100701) |
| **Scimplify** | AR&D - Metal Analysis Specialist | Unspecified (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100699) |
| **Scimplify** | Platform Engineer - Cloud Infra/FastAPI | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100674) |
| **Kuku Fm** | Video Editor | Bengaluru (Onsite) | `Design & UX` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://app.pyjamahr.com/careers?company=Kuku+FM&job_id=443121&company_uuid=8B92017E1E&utm_source=DIRECT&source=DIRECT&isHeaderVisible=undefined) |
| **Kuku Fm** | iOS Solution Architect | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://app.pyjamahr.com/careers?company=Kuku+FM&job_id=443138&company_uuid=8B92017E1E&utm_source=DIRECT&source=DIRECT&isHeaderVisible=undefined) |

*Showing 30 of 571 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
