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
- **Last Auto-Sync:** `2026-12-05T00:32:03Z`
- **Tracked Indian Startups:** `154` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **46** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `577` active roles (**87** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`354`), Delhi NCR (`65`), India (`36`), Pune (`35`), Mumbai (`30`)
- **Top Role Tracks:** Generalist / Ops (`150`), GTM & Growth (`110`), Operations & People (`96`), Systems & Infra (`74`), Product & Full-Stack (`68`)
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
| **Bureau** | Pre-Sales Lead – India & SEA (Solutions) | Bengaluru (Onsite) | `GTM & Growth` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/610342c1-b337-4e2f-8cc8-c4e35bdfeb38) |
| **Bureau** | Finance Manager | Bengaluru (Onsite) | `Operations & People` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/2f153653-450a-49ba-b6d2-c090c6427b39) |
| **Headout** | Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/12182874-e512-405c-8851-13931a5b4c69) |
| **Headout** | Software Engineer in Test | Bengaluru (Remote) | `Product & Full-Stack` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/575a9f45-486b-4368-a69c-aab596733817) |
| **Headout** | Assistant Manager - Legal & Compliance | Bengaluru (Remote) | `Operations & People` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/84c31b1a-1b1c-4449-9382-0a452f191ba7) |
| **Headout** | Program Manager | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/bf5adc3d-c1f6-4103-be7b-d0e6fe4fd532) |
| **Razorpay** | Senior Associate, Emerging Business | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4759912005) |
| **Rubrik India** | Senior Software Engineer - Systems Engineering | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Lightspeed / Greylock (Public)) | 1000 | [Apply](https://www.rubrik.com/company/careers/departments/job.8405194?gh_jid=8405194) |
| **Bosch India** | ASIC Verification EEJ 2026 | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165224493) |
| **Bosch India** | SAP SD and TM Functional consultant | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165217319) |
| **Bosch India** | IN_Bosch Rexroth India_Engineer / Executive_Project Purchasing | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165213464) |
| **Bosch India** | IN_Bosch Rexroth India_ Assistant Manager / Deputy Manager – Finance Controlling | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165194529) |
| **Bosch India** | Test Manager - ADAS | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165190418) |
| **Bosch India** | Senior Design Engineer - ECU Mechanics | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165178139) |
| **Bosch India** | Senior Design Engineer - ECU Mechanics | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165178548) |
| **Bosch India** | Reliability Engineer _CV | Pune (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165178238) |
| **Bosch India** | Active Test Engineer- Specialist | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165171829) |
| **Bosch India** | IN_Bosch Rexroth India_Executive / Assistant Manager_Project Purchasing | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165165929) |
| **Bosch India** | IN_Bosch Rexroth India_Engineer / Executive_Project Purchasing | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165165731) |
| **NielsenIQ India** | Senior Software Test Engineer (Manual + Automation with Playwright) | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165234795) |
| **NielsenIQ India** | Software Test Engineer (Automation, RCA, functional testing) | Pune (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165214959) |
| **NielsenIQ India** | Senior Research Executive | Mumbai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165211705) |
| **NielsenIQ India** | Senior Research Executive | Mumbai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165207078) |
| **NielsenIQ India** | Principal Data Operations Analyst (Automation) | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165178089) |
| **NielsenIQ India** | Coding Associate (Open End Coding/Verbatim Coding) | Delhi NCR (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165175069) |
| **NielsenIQ India** | Senior Data Operations Analyst, One Platform, Stat Ops | Delhi NCR (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165172380) |
| **AssetPlus** | Associate -Business Development | Kolkata (Onsite) | `GTM & Growth` | Zerodha Rainmatter (Eight Roads / Rainmatter) | 80 | [Apply](https://assetplus.keka.com/careers/jobdetails/99232) |
| **AssetPlus** | Area Manager - Business Development | Kolkata (Onsite) | `GTM & Growth` | Zerodha Rainmatter (Eight Roads / Rainmatter) | 80 | [Apply](https://assetplus.keka.com/careers/jobdetails/99183) |
| **Scimplify** | Research Associate – Personal Care & Home Care | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/99246) |
| **Padcare Labs** | Design & Development Engineer | Pune (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://padcarelabs.zohorecruit.in/jobs/Careers/169282000001937001/Design-Development-Engineer?source=CareerSite) |

*Showing 30 of 577 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
