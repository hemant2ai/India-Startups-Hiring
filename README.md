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
- **Last Auto-Sync:** `2026-12-08T22:57:26Z`
- **Tracked Indian Startups:** `152` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **43** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `566` active roles (**79** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`343`), Delhi NCR (`64`), Pune (`37`), Mumbai (`33`), India (`32`)
- **Top Role Tracks:** Generalist / Ops (`141`), GTM & Growth (`108`), Operations & People (`98`), Systems & Infra (`72`), Product & Full-Stack (`60`)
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
| **Headout** | Product Analyst | Bengaluru (Remote) | `Product Management` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/12182874-e512-405c-8851-13931a5b4c69) |
| **Headout** | Software Engineer in Test | Bengaluru (Remote) | `Product & Full-Stack` | VC Backed (Peak XV / Version One / Glade Brook) | 250 | [Apply](https://jobs.ashbyhq.com/headout/575a9f45-486b-4368-a69c-aab596733817) |
| **STAGE (Shark Tank S2)** | Global Workday / HRIS - Analyst - Human Capital | Delhi NCR (Onsite) | `Generalist / Ops` | Shark Tank India (Peyush / Aman / Namita + Blume) | 85 | [Apply](https://www.kkr.com/careers/career-opportunities/post?gh_jid=5978617004) |
| **Groww** | Finance Content Writer - Mutual Funds & Wealth Advisory | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5052631101) |
| **Groww** | Surveillance Associate | Mumbai (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5048922101) |
| **Razorpay** | Executive, Group Compliance | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761661005) |
| **Razorpay** | Senior Manager, Key Accounts | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4761656005) |
| **CRED** | regional collection manager (Delhi) - flows | Delhi NCR (Onsite) | `Generalist / Ops` | Scaleup / Fintech (Peak XV / Ribbit / Tiger) | 1200 | [Apply](https://jobs.lever.co/cred/35183d20-b929-4d86-a7d5-0ae283171da4) |
| **Meesho** | Senior Manager - FnE | Bengaluru (Onsite) | `Generalist / Ops` | Scaleup / YC Alumni (Elevation / Peak XV / SoftBank) | 2000 | [Apply](https://jobs.lever.co/meesho/af4d728a-83c1-4354-8e51-c03329e975ee) |
| **Freshworks** | Advisory Account Manager | Bengaluru (Onsite) | `Operations & People` | Scaleup / SaaS (Accel / Peak XV (NASDAQ)) | 4500 | [Apply](https://jobs.smartrecruiters.com/Freshworks/744000165908179) |
| **Bosch India** | Security Expert | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165995918) |
| **Bosch India** | Vehicle Diagnostic Content Author | Bengaluru (Onsite) | `GTM & Growth` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165966813) |
| **Bosch India** | IN_Bosch Rexroth India_Engineer / Executive_Mechanical Maintenance | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165953859) |
| **Bosch India** | Lead Front Line Manager - Electrical Assembly | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165945339) |
| **Bosch India** | BGSW_2026_React & Python Stack | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165908939) |
| **Bosch India** | IN_RBIN_2WP_Senior System Engineer - Cross domain and Innovation | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165907305) |
| **Bosch India** | Asst Manager- Supply chain Electronics | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165906688) |
| **Bosch India** | In_RBIC_Assistant manager - FLM Electrical | Pune (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165905619) |
| **Bosch India** | SAP FSA (FSM) Consultant | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165902940) |
| **Bosch India** | Senior Hardware Design Engineer – Braking Systems | Coimbatore (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165900418) |
| **NielsenIQ India** | Senior Analyst - Lease Accounting | Pune (Onsite) | `Operations & People` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166065289) |
| **NielsenIQ India** | Senior Product Manager | Pune (Onsite) | `Product Management` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166023169) |
| **NielsenIQ India** | Product Manager | Pune (Onsite) | `Product Management` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000166020146) |
| **NielsenIQ India** | Software Engineer | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165993369) |
| **NielsenIQ India** | Senior Research Executives | Mumbai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165967029) |
| **NielsenIQ India** | Senior Program Manager | Chennai (Onsite) | `Product Management` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165954569) |
| **NielsenIQ India** | Senior Software Engineer – Qlik Sense | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165946459) |

*Showing 30 of 566 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
