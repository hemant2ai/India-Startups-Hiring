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
- **Last Auto-Sync:** `2026-12-06T15:04:01Z`
- **Tracked Indian Startups:** `155` startups (**26** Pitch Shows: Shark Tank / WTFund / Super Founders / PTGR • **46** YC India • **38** Rainmatter • Peak XV / Accel / Lightspeed)
- **Live Open Indian Roles:** `588` active roles (**47** New < 48h • **4** Founding Builders ≤15/Title)
- **Top Hubs:** Bengaluru (`367`), Delhi NCR (`62`), Pune (`38`), India (`35`), Mumbai (`31`)
- **Top Role Tracks:** Generalist / Ops (`148`), GTM & Growth (`111`), Operations & People (`106`), Systems & Infra (`74`), Product & Full-Stack (`69`)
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
| **Bosch India** | Embedded SW Developer | Bengaluru (Onsite) | `Systems & Infra` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165535449) |
| **NielsenIQ India** | Project Delivery Specialist (Sampling/Survey) | Delhi NCR (Onsite) | `Generalist / Ops` | India Tech GCC (Advent / KKR) | 2500 | [Apply](https://jobs.smartrecruiters.com/NielsenIQ/744000165538809) |
| **AEREO** | Software Development Engineer - IV (QC08966) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/yAqJsEq5QaglY9zJUwp4bkNdpGQCX1RwncY1hEyK2Do=) |
| **AEREO** | Drone Pilots (QC08912) | India (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/Wi5yqv9L00lDOnodT25fW1VOYxgSuZEurEx-bx5hEtc=) |
| **AEREO** | Intern- UAV Systems Engineer (QC08268) | Bengaluru (Onsite) | `Systems & Infra` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/x7wmZiQIwHRzWpSoA7YiPb8vj9rgAEmI5GCFz20aKbo=) |
| **AEREO** | Assistant Manager-Finance (QC08851) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/EIyimJ_aVcD1WO5mvE9tX3XQacykdUEn_TZkhKaLrak=) |
| **AEREO** | Intern-Flight Operations Support (QC09044) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/aqfSEy8jLm2gq4-fDvmY4_yrI4AMO_Veq2e9ZY8QVT4=) |
| **AEREO** | Lead - Flight Operations (QC09077) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/8IBkQxA65JNhKJArg9BB-yGBR7BfX5tNg9QAEV2hcPQ=) |
| **AEREO** | Motion Graphics Designer (QC09085) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/8Wi6xkcD-qJhnPtyGWJGN3I4Uzb6zmFRgVws51nRMKw=) |
| **AEREO** | GIS Developer (QC09016) | Bengaluru (Onsite) | `Product & Full-Stack` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/1Qy1OFX8FzDOTJ-u5HPlcYx-mt0UZdyv0c0CbmgRCfw=) |
| **AEREO** | Product Trainer (QC09065) | Bengaluru (Onsite) | `Generalist / Ops` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/4-ch8rQwBWw-JuEhNpNm-nLtN1tzeyLW0xOoWc0b9O8=) |
| **AEREO** | Intern- Talent Acquisition (QC09099) | Bengaluru (Onsite) | `Operations & People` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/iP7wXtERG2z1YjYCIBDzzhgOoZaq7fWsADU5CEEHa6M=) |
| **AEREO** | Senior Product Manager (QC09100) | Bengaluru (Onsite) | `Product Management` | 3one4 Portfolio (3one4 Capital) | N/A | [Apply](https://hire.aereonauts.aereo.io/company_career/jXzv9yjgI8LlJf3F_IffIhbcbl4uhzJeNtRCZyKjMoc=) |
| **Airkit** | Salesforce User experience / Experience / UX Architect | Bengaluru (Onsite) | `Generalist / Ops` | Accel Portfolio (Accel) | N/A | [Apply](https://www.salesforce.com/company/careers/jobs/JR367123/salesforce-user-experience-experience-ux-architect/) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352879) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352890) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352889) |
| **OPOWER** | Senior Quality Engineer | Hyderabad (Onsite) | `Product & Full-Stack` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352584) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352885) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352882) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352888) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352891) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352849) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352844) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352843) |
| **OPOWER** | Principal Technical Account Manager | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352764) |
| **OPOWER** | Accounting Support A1-Fin | Bengaluru (Onsite) | `Operations & People` | Accel Portfolio (Accel) | N/A | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/jobearch/jobs/352850) |
| **Bosch India** | Associate Project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165387458) |
| **Bosch India** | Associate project Manager | Bengaluru (Onsite) | `Product Management` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165385813) |
| **Bosch India** | Asst Manager- Supply chain Eelctronics | Bengaluru (Onsite) | `D2C & Marketplace Ops` | India Tech GCC (Bosch Global Software) | 5000 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165377908) |

*Showing 30 of 588 live Indian startup roles. Browse all startups (including Shark Tank India), Indian ESOP Auditor, & Funding RSS in the [Live India Web Portal](https://hemant2ai.github.io/India-Startups-Hiring/) or [`India_Startup_Jobs.csv`](India_Startup_Jobs.csv).*
<!-- INDIA_TABLE:END -->
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
