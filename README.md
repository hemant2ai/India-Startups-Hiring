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
- **Last Auto-Sync:** `2026-12-10T02:10:54Z`
- **Tracked Indian Startups:** `151` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **42** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `573` active roles (**73** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`343`), Delhi NCR (`67`), Pune (`37`), India (`36`), Mumbai (`31`)
- **Top Role Tracks:** Generalist / Ops (`149`), GTM & Growth (`111`), Operations & People (`98`), Systems & Infra (`68`), Product & Full-Stack (`59`)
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
| **Sarvam AI** | Legal Counsel - Commercial Contracts | Bengaluru (Onsite) | `Operations & People` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/562b204a-a10e-468e-aa12-5bea6605a546) |
| **Bolna AI** | Data Scientist | Bengaluru (Onsite) | `AI / ML & Agents` | YC India (Y Combinator) | 21 | [Apply](https://jobs.ashbyhq.com/bolna/5224acad-a878-41ae-88da-b2be6678b3d0) |
| **Plane** | Staff Software Engineer, Backend (Python) | India (Onsite) | `Systems & Infra` | Peak XV Surge (Peak XV Surge / OSS) | 75 | [Apply](https://jobs.ashbyhq.com/plane/d992de0a-dc1f-4db1-8aa0-959edbd21288) |
| **Groww** | Manager - NBFC Compliance | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5059901101) |
| **Razorpay** | Associate Business Analyst | Bengaluru (Onsite) | `Systems & Infra` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761648005) |
| **Zscaler India** | Threat Researcher | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5266827007) |
| **CRED** | lending partnerships | Bengaluru (Onsite) | `GTM & Growth` | Scaleup / Fintech (Peak XV / Ribbit / Tiger) | 1200 | [Apply](https://jobs.lever.co/cred/8a9aaa64-fddd-4369-80f5-44f9bfd463ed) |
| **Meesho** | Deputy Manager - Treasury | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/6344c11f-a316-4532-8bba-6241e9532962) |
| **Meesho** | Senior Manager - Financial Services | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/88aadd70-f5cb-473b-830f-9c15c8ab00e8) |
| **Bosch India** | ServiceNow Developer – Service Catalog & Employee Portal | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166211209) |
| **Bosch India** | Product Engineering | Coimbatore (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166137368) |
| **Bosch India** | IN_RBAI_ECR & Project management_IN | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166130709) |
| **Bosch India** | Senior Front End Developer - React and AI Augmentation | Coimbatore (Onsite) | `AI / ML & Agents` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166122818) |
| **Bosch India** | IN_Bosch Rexroth India_Engineer / Executive_Design | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166121769) |
| **NielsenIQ India** | Digital Content & Learning Technology Specialist | Pune (Onsite) | `GTM & Growth` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166302571) |
| **NielsenIQ India** | Learning Platform & Customer Education Administrator | Pune (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166301004) |
| **NielsenIQ India** | Learning Analytics & Adoption Consultant | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166297570) |
| **NielsenIQ India** | Data Operations Manager (Stat Ops/CSM) | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166287050) |
| **NielsenIQ India** | Data Processing Specialist (Quantum and SPSS) | Delhi NCR (Hybrid) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166275110) |
| **NielsenIQ India** | Associate Manager - Catalogue | Chennai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166255009) |
| **NielsenIQ India** | Principal Data Operations Analyst (Python and cloud Experience) | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166249649) |
| **NielsenIQ India** | Principal Support Engineer | Chennai (Hybrid) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166217952) |
| **NielsenIQ India** | Senior Engineer, IAM with Devops & Secret Management tools (Hashicorp vault/Conjur/Cyberark) | Chennai (Hybrid) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166146869) |
| **NielsenIQ India** | Project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166127139) |
| **NielsenIQ India** | Sr. Customer Support Analyst | Pune (Onsite) | `GTM & Growth` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166125569) |
| **NielsenIQ India** | Expert, NIQ One Platform | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166123474) |
| **AssetPlus** | Relationship Manager- Health Insurance | Chennai (Onsite) | `Generalist / Ops` | Zerodha Rainmatter (Eight Roads / Rainmatter) | 80 | [Apply](https://assetplus.keka.com/careers/jobdetails/99805) |
| **Dozee** | Associate- Customer Success | India (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://jobs.lever.co/dozee/7354dbf0-2047-4718-ad21-e81ec553f468) |
| **Kuku Fm** | Senior Executive - IT Support | Mumbai (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://app.pyjamahr.com/careers?company=Kuku+FM&job_id=440187&company_uuid=8B92017E1E&utm_source=DIRECT&source=DIRECT&isHeaderVisible=undefined) |
| **Kuku Fm** | Video Editor - US English / Hindi | India (Onsite) | `Design & UX` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://app.pyjamahr.com/careers?company=Kuku+FM&job_id=440219&company_uuid=8B92017E1E&utm_source=DIRECT&source=DIRECT&isHeaderVisible=undefined) |

*Showing 30 of 573 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
