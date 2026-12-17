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
- **Last Auto-Sync:** `2026-12-17T21:44:01Z`
- **Tracked Indian Startups:** `150` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **42** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `584` active roles (**85** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`352`), Delhi NCR (`69`), India (`38`), Pune (`32`), Chennai (`29`)
- **Top Role Tracks:** Generalist / Ops (`152`), GTM & Growth (`111`), Operations & People (`95`), Systems & Infra (`75`), Product & Full-Stack (`70`)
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
| **Sarvam AI** | Accounts Receivable Executive | Bengaluru (Onsite) | `Operations & People` | VC / AI (Peak XV / Lightspeed) | 65 | [Apply](https://jobs.ashbyhq.com/sarvam/1188bedf-ec6b-4e3a-88a7-fa5eae91687f) |
| **Smallest.ai** | Backend Engineer - Payments | Bengaluru (Onsite) | `Systems & Infra` | Peak XV Surge (3One4 / Peak XV Surge) | 18 | [Apply](https://jobs.ashbyhq.com/smallest/ee55fa7b-c0b6-47fe-89f6-b1db15b4b00c) |
| **Groww** | Senior Associate - Internal Audit | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 1200 | [Apply](https://job-boards.eu.greenhouse.io/groww/jobs/5080412101) |
| **Razorpay** | Executive, Finance | Bengaluru (Onsite) | `Operations & People` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4765352005) |
| **Razorpay** | Manager, Banking Alliances | Mumbai (Onsite) | `Generalist / Ops` | Scaleup / Fintech (YC / Peak XV / Tiger) | 2500 | [Apply](https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited/jobs/4751749005) |
| **Rubrik India** | Orders & Installed Base Specialist | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Lightspeed / Greylock (Public)) | 1000 | [Apply](https://www.rubrik.com/company/careers/departments/job.8492525?gh_jid=8492525) |
| **Zscaler India** | Sr. Staff Site Reliability Engineer (SRE / Dev-Python) | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Public Cloud Security) | 1500 | [Apply](https://job-boards.greenhouse.io/zscaler/jobs/5318468007) |
| **Dozee** | Senior Firmware Engineer | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital / Prime Venture) | 150 | [Apply](https://jobs.lever.co/dozee/b4e657bf-3fea-44cf-b444-fa4bd4243ce8) |
| **Bosch India** | SAP HR ABAP Functional consultant | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167652379) |
| **Bosch India** | 2026/03: HW Developer (PS-DC Projects) | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167649028) |
| **Bosch India** | SAP System Landscape & RISE Transformation Architect | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167626210) |
| **Bosch India** | Senior Data Analyst / Business Analyst (Power BI & Power Platform) for LEADS Activities | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167611390) |
| **Bosch India** | Senior EMC Design Engineer (MS/ENX) | Coimbatore (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167607560) |
| **Bosch India** | Senior EMC Design Engineer | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167604590) |
| **Bosch India** | Scrum Master_ECT | Coimbatore (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167589589) |
| **NielsenIQ India** | Principal Data Engineer | Chennai (Onsite) | `Systems & Infra` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167708201) |
| **NielsenIQ India** | Senior Manager, Engineering | Chennai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167659138) |
| **NielsenIQ India** | Associate Manager - Catalogue | Chennai (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000167614149) |
| **Snitch (Shark Tank S2)** | Category Intern – Long Tail | Bengaluru (Onsite) | `D2C & Marketplace Ops` | Shark Tank India (All Sharks + SWC Global) | 180 | [Apply](https://snitch.keka.com/careers/jobdetails/100904) |
| **Slurrp Farm** | Executive Assistant & Chief of Staff | Delhi NCR (Onsite) | `Operations & People` | VC Backed (Fireside Ventures / Peak XV) | 120 | [Apply](https://slurrp.keka.com/careers/jobdetails/150417) |
| **Slurrp Farm** | Associate Creative Director | Delhi NCR (Onsite) | `Generalist / Ops` | VC Backed (Fireside Ventures / Peak XV) | 120 | [Apply](https://slurrp.keka.com/careers/jobdetails/150413) |
| **Slurrp Farm** | Motion Graphics Designer | Delhi NCR (Onsite) | `Generalist / Ops` | VC Backed (Fireside Ventures / Peak XV) | 120 | [Apply](https://slurrp.keka.com/careers/jobdetails/150347) |
| **Slurrp Farm** | Video Producer & Editor | Delhi NCR (Onsite) | `Generalist / Ops` | VC Backed (Fireside Ventures / Peak XV) | 120 | [Apply](https://slurrp.keka.com/careers/jobdetails/150338) |
| **Ayr Energy** | Control Engineer | Hyderabad (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://ats.rippling.com/ayr-careers/jobs/2ca52a5c-93e9-4f78-908a-f1f45549a197) |
| **AEREO** | Intern- UAV Systems Engineer (QC08268) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/qrLe58b5j_JfnGw2T3Ruo5OJQlUFUK2-hQyea5KcFXo=) |
| **AEREO** | Assistant Manager-Finance (QC08851) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/HhP48HEeJBWEyg8f_6Q-bjsXbWjj-eH5F15AdWcJhv4=) |
| **AEREO** | Intern- Talent Acquisition (QC09099) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/719WNuoEeebxp9_5hoM5BkL3UMYYQBYpUwd7woDLNhk=) |
| **AEREO** | Senior Product Manager (QC09100) | Bengaluru (Onsite) | `Product Management` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/yogT3UkM7zo5JBLuTj8R9s-vfhf_mIh9taHSqQgqzPk=) |
| **AEREO** | Intern-Flight Operations Support (QC09044) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/At51M3QokBZN1rEoNXynU4b_apNTBiHvCL32hIBgWOI=) |
| **AEREO** | Software Development Engineer - IV (QC08966) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/bSU2w0V8XTqEGEYPzNkWaaivqqLvJU-3HXntUYW-3v4=) |

*Showing 30 of 584 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
