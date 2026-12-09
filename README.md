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
- **Last Auto-Sync:** `2026-12-09T09:06:33Z`
- **Tracked Indian Startups:** `151` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **42** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `567` active roles (**85** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`341`), Delhi NCR (`65`), Pune (`36`), Mumbai (`33`), India (`33`)
- **Top Role Tracks:** Generalist / Ops (`146`), GTM & Growth (`109`), Operations & People (`96`), Systems & Infra (`69`), Product & Full-Stack (`59`)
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
| **Bolna AI** | Data Scientist | Bengaluru (Onsite) | `AI / ML & Agents` | YC India (Y Combinator) | 21 | [Apply](https://jobs.ashbyhq.com/bolna/5224acad-a878-41ae-88da-b2be6678b3d0) |
| **Razorpay** | Associate Business Analyst | Bengaluru (Onsite) | `Systems & Infra` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761648005) |
| **Zscaler India** | Threat Researcher | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5266827007) |
| **Meesho** | Deputy Manager - Treasury | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/6344c11f-a316-4532-8bba-6241e9532962) |
| **Bosch India** | Product Engineering | Coimbatore (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166137368) |
| **Bosch India** | IN_RBAI_ECR & Project management_IN | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166130709) |
| **Bosch India** | Senior Front End Developer - React and AI Augmentation | Coimbatore (Onsite) | `AI / ML & Agents` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166122818) |
| **Bosch India** | IN_Bosch Rexroth India_Engineer / Executive_Design | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000166121769) |
| **NielsenIQ India** | Senior Engineer, IAM with Devops & Secret Management tools (Hashicorp vault/Conjur/Cyberark) | Chennai (Hybrid) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166146869) |
| **NielsenIQ India** | Software Engineer (Frontend-React) | Chennai (Hybrid) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166130021) |
| **NielsenIQ India** | Project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166127139) |
| **NielsenIQ India** | Sr. Customer Support Analyst | Pune (Onsite) | `GTM & Growth` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166125569) |
| **NielsenIQ India** | Expert, NIQ One Platform | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166123474) |
| **AssetPlus** | Relationship Manager- Health Insurance | Chennai (Onsite) | `Generalist / Ops` | Zerodha Rainmatter (Eight Roads / Rainmatter) | 80 | [Apply](https://assetplus.keka.com/careers/jobdetails/99805) |
| **Sarvam AI** | Software Development Engineer 2 | Delhi NCR (Onsite) | `Product & Full-Stack` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/86ae80f8-b7eb-43a4-afde-fef58e77e23e) |
| **Sarvam AI** | Enterprise Sales Specialist, Document AI | Bengaluru (Onsite) | `GTM & Growth` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/bb8bcab4-3981-4b0b-b03f-100fb3d52c31) |
| **Headout** | Lead Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/e2a14513-97ae-4a57-821e-5e3a052f4b1e) |
| **Headout** | Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/12182874-e512-405c-8851-13931a5b4c69) |
| **Headout** | Software Engineer in Test | Bengaluru (Remote) | `Product & Full-Stack` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/575a9f45-486b-4368-a69c-aab596733817) |
| **STAGE (Shark Tank S2)** | Global Workday / HRIS - Analyst - Human Capital | Delhi NCR (Onsite) | `Generalist / Ops` | Shark Tank India (Peyush / Aman / Namita + Blume) | 85 | [Apply](https://www.kkr.com/careers/career-opportunities/post?gh_jid=5978617004) |
| **Groww** | Finance Content Writer - Mutual Funds & Wealth Advisory | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5052631101) |
| **Groww** | Surveillance Associate | Mumbai (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5048922101) |
| **Razorpay** | Executive, Group Compliance | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761661005) |
| **Razorpay** | Manager, Enterprise Partnership | Delhi NCR (Onsite) | `GTM & Growth` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4756464005) |
| **Razorpay** | Senior Manager, Key Accounts | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761656005) |
| **CRED** | regional collection manager (Delhi) - flows | Delhi NCR (Onsite) | `Generalist / Ops` | Scaleup / Fintech (Peak XV / Ribbit / Tiger) | 1200 | [Apply](https://jobs.lever.co/cred/35183d20-b929-4d86-a7d5-0ae283171da4) |
| **Meesho** | Senior Manager - FnE | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/af4d728a-83c1-4354-8e51-c03329e975ee) |
| **Freshworks** | Advisory Account Manager | Bengaluru (Onsite) | `Operations & People` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000165908179) |
| **Bosch India** | Security Expert | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165995918) |
| **Bosch India** | Vehicle Diagnostic Content Author | Bengaluru (Onsite) | `GTM & Growth` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165966813) |

*Showing 30 of 567 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
