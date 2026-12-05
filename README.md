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
- **Last Auto-Sync:** `2026-12-05T23:44:03Z`
- **Tracked Indian Startups:** `154` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **46** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `577` active roles (**63** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`357`), Delhi NCR (`65`), Pune (`36`), India (`35`), Mumbai (`30`)
- **Top Role Tracks:** Generalist / Ops (`146`), GTM & Growth (`110`), Operations & People (`98`), Systems & Infra (`73`), Product & Full-Stack (`69`)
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
| **Bosch India** | Associate Project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165387458) |
| **Bosch India** | Associate project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165385813) |
| **Bosch India** | Asst Manager- Supply chain Eelctronics | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377908) |
| **Bosch India** | Hardware Design Engineer | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377483) |
| **Bosch India** | SWPjM | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377728) |
| **Bosch India** | SPjM -Sub Project manager for Automotive Software Project | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377628) |
| **Bosch India** | Application Engineering ADAS | Bengaluru (Onsite) | `Generalist / Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377538) |
| **Bosch India** | Calibration Engineer - Gasoline at Pune | Pune (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377488) |
| **Bosch India** | Reliability Engineer _ADAS | Bengaluru (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377410) |
| **Bosch India** | Calibration Engineer - Diagnosis & OBD | Pune (Onsite) | `Product & Full-Stack` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377408) |
| **Bosch India** | Calibration - Air system and Emission for Diesel and Gasoline | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377078) |
| **The Eplane Company** | Senior Technician - Plumbing | Chennai (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://eplane.zohorecruit.in/jobs/Careers/211173000009551554/Senior-Technician---Plumbing?source=CareerSite) |
| **AEREO** | Intern- UAV Systems Engineer (QC08268) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/9ETKu7BKijve-otwT2P9hst7nvklGZeyl6dzJJVi71s=) |
| **AEREO** | Assistant Manager-Finance (QC08851) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/xPc_dB_gKP9UcXo4iM7trC2jMt3EP5nLRa7o2p6oRr0=) |
| **AEREO** | GIS Developer (QC09016) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/zW1K4xCNV7H1UpcpGTPYpO0TaXiteZ93mj2maPbW5A4=) |
| **AEREO** | Software Development Engineer - IV (QC08966) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/NIwrRAH8pMyYtQG-BvcH-ioxERLGVqU8oUbTuU45KPQ=) |
| **AEREO** | Lead - Flight Operations (QC09077) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/JX2WifSY5HVpN2kZy-WlboSc0C35A0PDqFCeCSHVxi8=) |
| **AEREO** | Intern-Flight Operations Support (QC09044) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/py76m-3N1tACiGSCC2KqBeXeNeePwLdnfCtAXeWx_80=) |
| **AEREO** | Product Trainer (QC09065) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/gJimhl5VDPN1Vtb31C28RLjXjXY_7iefI8OVTmpgxag=) |
| **AEREO** | Drone Pilots (QC08912) | India (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/LdWiaBew9PWNrVaoqahs64TIU9Q03_UdRLUX7FGgCrQ=) |
| **AEREO** | Intern- Talent Acquisition (QC09099) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/pGT1LII4rx9PYUPBRNHh8Y8NViHiyo2NlgVy67VqDtM=) |
| **AEREO** | Senior Product Manager (QC09100) | Bengaluru (Onsite) | `Product Management` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/swqwMnp5V2HRXIdO5wo_G6FBIGrH1BGpcIFSd9siIbg=) |
| **AEREO** | Motion Graphics Designer (QC09085) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/dh-AkBO1scLY112jnbKNsJzAAX4AXQFA5LA572Dd_Pk=) |
| **Lokal** | PM II /SPM | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://apply.workable.com/lokal-app/j/7978D36E55) |
| **Pazcare** | Customer Success Manager, Enterprise | Bengaluru (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://www.pazcare.com/careers-customer-success-manager-enterprise) |
| **Pazcare** | Sales Development Representative | Bengaluru (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://www.pazcare.com/careers-sales-development-representative) |
| **Pazcare** | SME & Startup Sales Associate | Bengaluru (Onsite) | `GTM & Growth` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://www.pazcare.com/careers-sme-startup-sales-associate) |
| **OPOWER** | Contracts Administrator 2-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/346574) |
| **OPOWER** | Contracts Administrator 2-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/341468) |
| **Bureau** | Pre-Sales Lead – India & SEA (Solutions) | Bengaluru (Onsite) | `GTM & Growth` | VC / Fintech (Sorenson / Quona / Blume) | 95 | [Apply](https://jobs.ashbyhq.com/bureau/610342c1-b337-4e2f-8cc8-c4e35bdfeb38) |

*Showing 30 of 577 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
