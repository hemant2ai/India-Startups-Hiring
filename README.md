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
- **Last Auto-Sync:** `2026-12-19T11:23:40Z`
- **Tracked Indian Startups:** `150` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **42** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `570` active roles (**58** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`344`), Delhi NCR (`66`), India (`37`), Pune (`34`), Chennai (`32`)
- **Top Role Tracks:** Generalist / Ops (`143`), GTM & Growth (`112`), Operations & People (`94`), Systems & Infra (`75`), Product & Full-Stack (`67`)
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
| **Scimplify** | Research Chemist (Hydrometallurgy) | Unspecified (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital / Bertelsmann / Omnivore) | 180 | [Apply](https://scimplify.keka.com/careers/jobdetails/101159) |
| **AEREO** | Intern- UAV Systems Engineer (QC08268) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/8hf5uqmxatDpVLVcCEM63zguCCJ5dmj7RYUyw60FYUE=) |
| **AEREO** | Assistant Manager-Finance (QC08851) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/v_2oNvkmx7Uv4EdKsF84Z4916BROS9ylXUJ6cAxbquA=) |
| **AEREO** | Intern-Flight Operations Support (QC09044) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/tLgmQ8XSfqeSbOcRcHihAQ3DikR6dY_vLuVSi3afRPQ=) |
| **AEREO** | Drone Pilots (QC08912) | India (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/2Wscilv5PO5tP-9kQgLHo5UVXuTZCpQ_ZQmTYHykBks=) |
| **AEREO** | GIS Developer (QC09016) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/VehnbNdv1q3CsCtzH4-pPP4R3_pH1TlLV-pNAgfpx1g=) |
| **AEREO** | Product Trainer (QC09065) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/uIJ5_JZTnTWpIYVBYfOj2lIO9P2t-aD7xKgRJsFMNDQ=) |
| **AEREO** | Senior Product Manager (QC09100) | Bengaluru (Onsite) | `Product Management` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/OTSRCUcqWnC1KSz3JgBvwldd57ymZzHlg73g-5XFZBk=) |
| **AEREO** | Lead - Flight Operations (QC09077) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/jRhaSLJeZb6tg1e8qR940FyOzKtUtwRhs0XypFH_2D8=) |
| **AEREO** | Intern- Software Development (Backend) (QC08849) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/hvX-avkfp6THOb8IT8Vj68iY_pBUiV598xxUMU8l2h8=) |
| **AEREO** | Intern- Talent Acquisition (QC09099) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/CoGQ-ivNMLY25WP2bd2TpCW1QMFCF3R9-MUPqamjzyw=) |
| **AEREO** | Motion Graphics Designer (QC09085) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/C6cQbEMQDUzBbTlVfdrIxdHvuI_OhQfK2XA3DrGraVg=) |
| **AEREO** | Lead Engineer - Flight Controls & Firmware (QC09139) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/NgbglXHHRjQQWVn6OnulinBGd32wnTI6ZqbeyMOqHKs=) |
| **AEREO** | Intern- Sales Development (QC08308) | Bengaluru (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/LIKWZEJfNY9kNEdL5CBbFJ-XJVKgg3CjJDYyVBAWrLI=) |
| **Meragi** | Strategy & Growth Manager | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174765) |
| **Meragi** | Event Sales Manager - Destination Weddings | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174768) |
| **Meragi** | Relationship Manager - Destination Weddings | Bengaluru (Onsite) | `Generalist / Ops` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174767) |
| **Meragi** | Performance Marketing Manager | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174757) |
| **Meragi** | Analyst (Marketing) | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174759) |
| **Meragi** | Brand Manager | Bengaluru (Onsite) | `GTM & Growth` | Accel Portfolio (Accel) | N/A | [Apply](https://meragi.keka.com/careers/jobdetails/174762) |
| **Bureau** | Security Research Engineer – Android RASP | Bengaluru (Onsite) | `Systems & Infra` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/9a42b5fc-04bf-40eb-8d45-d60baf4a228b) |
| **Bureau** | Security Research Engineer - iOS RASP | Bengaluru (Onsite) | `Systems & Infra` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/5e7bc895-c7ff-420a-b8e3-fb128bca2a30) |
| **Rubrik India** | Senior Payroll Specialist - EMEA | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Lightspeed / Greylock (Public)) | 1000 | [Apply](https://www.rubrik.com/company/careers/departments/job.8500174?gh_jid=8500174) |
| **Bosch India** | Senior Technical lead for microcontroller/SoC hardware application development | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167864638) |
| **Bosch India** | Product Certification Engineer – Power tools | Chennai (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167862639) |
| **Bosch India** | IN_RBIN_ Senior Engineer Quality Management System | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167821570) |
| **Bosch India** | ServiceNow AI Developer | Bengaluru (Onsite) | `AI / ML & Agents` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167808616) |
| **Bosch India** | ServiceNow Developer – IT Operations Management (ITOM) | Bengaluru (Onsite) | `Operations & People` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167807859) |
| **Bosch India** | ServiceNow Developer – Hardware Asset Management (HAM) | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167807799) |
| **Bosch India** | IN_RBIN_Assistant Manager / Deputy Manager – Mechanical Design - Special Purpose Machines and Assembly Automation | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000167802249) |

*Showing 30 of 570 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
