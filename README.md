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
- **Last Auto-Sync:** `2026-12-11T13:16:08Z`
- **Tracked Indian Startups:** `152` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **43** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `559` active roles (**65** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`344`), Delhi NCR (`59`), India (`36`), Pune (`34`), Chennai (`30`)
- **Top Role Tracks:** Generalist / Ops (`137`), GTM & Growth (`106`), Operations & People (`95`), Systems & Infra (`71`), Product & Full-Stack (`64`)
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
| **Bureau** | Product Manager (RASP) | Bengaluru (Onsite) | `Product Management` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/bc97c429-c6d2-46d5-a5a8-addc8d6e7576) |
| **Freshworks** | Detection Security Manager | Chennai (Onsite) | `Systems & Infra` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000166591009) |
| **Bosch India** | Senior Engineer -  Hardware (Audio Power Amplifier) | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166652948) |
| **Bosch India** | Content Artist (3D), Testing & Technical Deployment Consultant | Bengaluru (Onsite) | `GTM & Growth` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166652518) |
| **Bosch India** | Expert - Tech Lead  Circuit Design Engineer_VM | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166611348) |
| **Bosch India** | Mechanical Design Specialist -  (UG NX tool) | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166598158) |
| **Bosch India** | Product Data & Change Management specialist (Power tools) | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166595459) |
| **Bosch India** | Application SW Dev Experts, Matlab Modelling | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166588489) |
| **Scimplify** | Sr. Manager - Flavour and Fragrance - Ingredients | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/100246) |
| **Unbox Robotics** | Executive Assistant to CEO | Pune (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital / Beenext / WEH) | 95 | [Apply](https://unboxrobotics.keka.com/careers/jobdetails/149843) |
| **Composio** | Member Technical Staff - Cloud Infrastructure | India (Onsite) | `Systems & Infra` | VC / AI (Elevation / Lightspeed) | 28 | [Apply](https://jobs.ashbyhq.com/composio/fd88d7d4-6ccc-438c-985e-d20ab833593a) |
| **Razorpay** | Manager,Growth Marketing | Bengaluru (Onsite) | `GTM & Growth` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4760744005) |
| **Razorpay** | Product Manager II | Bengaluru (Onsite) | `Product Management` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759463005) |
| **Dozee** | Mechanical Design Engineer | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital / Prime Venture) | 150 | [Apply](https://jobs.lever.co/dozee/477b7e16-b914-4b19-baf2-4ae141a791c2) |
| **Meesho** | Product Manager II - Voice AI | Bengaluru (Onsite) | `Product Management` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/b7a70580-e63c-4ea2-a6eb-d3a7053a86a6) |
| **Bosch India** | ITS_Associate_IT Support | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166473698) |
| **Bosch India** | GenAI/Agentic AI specialists | Bengaluru (Onsite) | `AI / ML & Agents` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166471249) |
| **Bosch India** | Reliability Engineer _CV | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166462418) |
| **Bosch India** | Senior Hardware Design Engineer for Consumer Electronics | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166450636) |
| **Bosch India** | Mechanical Design Engineer (Specialist) - Design of an Industrial welding controller | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166449174) |
| **Bosch India** | Logistics Material Planner - Sr. Engineer | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166441249) |
| **Bosch India** | Senior High Speed Hardware Engineer | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166426799) |
| **Bosch India** | IN_Bosch Rexroth India_Executive/Assistant Manager_Manufacturing | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166424169) |
| **Bosch India** | IN_Bosch Rexroth India_Executive / Assistant Manager_Manufacturing, Operations & Engineering | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166423489) |
| **Bosch India** | IT Solution Engineer – SAP/ERP & Output Management | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166395799) |
| **Bosch India** | IN_RBAI_Project lead for S4 Hana rollout_IN | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166371539) |
| **Bosch India** | Product Engineering | Coimbatore (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166370149) |
| **Bosch India** | Market & Competitive Intelligence Manager_DM/M | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166369009) |
| **NielsenIQ India** | HR Shared Service Employee Experience Specialist | Pune (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166531069) |
| **NielsenIQ India** | Indirect Tax Senior Analyst | Pune (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166520907) |

*Showing 30 of 559 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
