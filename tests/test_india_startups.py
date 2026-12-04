from datetime import datetime, timedelta, timezone
import tempfile
import unittest
from pathlib import Path

import filter as in_filter
import issue_ingest
import link_checker
import notify_webhooks
import sync_india_startups
import updater


class TestIndiaStartupsHub(unittest.TestCase):
    def test_city_role_comp_and_founding_classifiers(self) -> None:
        self.assertEqual(sync_india_startups.infer_indian_city("Bengaluru, KA, India"), ("Bengaluru", "Onsite"))
        self.assertEqual(sync_india_startups.infer_indian_city("Gurugram, Haryana (Hybrid)"), ("Delhi NCR", "Hybrid"))
        self.assertEqual(sync_india_startups.infer_indian_city("Remote, India"), ("Remote India", "Remote"))

        self.assertEqual(sync_india_startups.classify_role_track("Founding AI Engineer"), "Founding Engineer")
        self.assertEqual(sync_india_startups.classify_role_track("Founding Recruiter"), "Operations & People")
        self.assertEqual(sync_india_startups.classify_role_track("Platform Partnerships Lead"), "GTM & Growth")
        self.assertEqual(sync_india_startups.classify_role_track("Senior Product Manager"), "Product Management")
        self.assertEqual(sync_india_startups.classify_role_track("Founding Designer"), "Design & UX")
        self.assertEqual(sync_india_startups.classify_role_track("Associate - Marketplace"), "D2C & Marketplace Ops")

        self.assertTrue(sync_india_startups.is_effective_founding({"Role Track": "Systems & Infra", "Team Size": "10"}))
        self.assertFalse(sync_india_startups.is_effective_founding({"Role Track": "Operations & People", "Team Size": "4"}))
        self.assertFalse(sync_india_startups.is_effective_founding({"Role Track": "Product Management", "Team Size": "8"}))
        self.assertFalse(sync_india_startups.is_effective_founding({"Role Track": "Design & UX", "Team Size": "5"}))
        self.assertEqual(sync_india_startups.estimate_stage_benchmark({"Size Tier": "True Founding (1–10)", "Role Track": "Systems & Infra"}), "")

        self.assertEqual(sync_india_startups.extract_comp_india("CTC: ₹24 - ₹36 LPA + ESOPs"), "₹24–36 LPA + ESOPs")
        self.assertEqual(sync_india_startups.extract_funding_meta("Smallest raises $4M Seed from 3One4"), ("Smallest", "$4M", "Seed"))

    def test_mocked_sync_filter_rss_links_and_ingest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            sources = tdir / "sources.json"
            sources.write_text(
                '{"ashby_boards":[{"slug":"composio","organization":"Composio","vc_backers":"Lightspeed","stage":"Seed","batch":"Seed","team_size":28,"city":"Bengaluru","ecosystem":"VC / AI"}],'
                '"greenhouse_boards":[{"slug":"groww","organization":"Groww","vc_backers":"YC / Peak XV","stage":"Growth","batch":"YC","team_size":100,"city":"Bengaluru","ecosystem":"YC India"}],'
                '"lever_boards":[{"slug":"fampay","organization":"FamPay","vc_backers":"YC / Peak XV","stage":"Series A","batch":"YC","team_size":85,"city":"Bengaluru","ecosystem":"YC India"}],'
                '"curated_startups":[{"organization":"STAGE","batch":"Shark Tank S2","stage":"Series A","vc_backers":"Sharks","team_size":85,"city":"Delhi NCR","ecosystem":"Shark Tank India","website":"https://stage.in","career_url":"https://stage.in"}],'
                '"yc_india":{"enabled":true,"hiring_url":"https://yc.test/in.json","probe_limit":5},'
                '"funding_rss":[{"name":"Entrackr","url":"https://entrackr.test/rss"}]}',
                encoding="utf-8",
            )

            def fake_json(url: str):
                if "ashbyhq.com" in url and "composio" in url:
                    return {"jobs": [{"title": "Founding AI Engineer", "jobUrl": "https://jobs.ashbyhq.com/composio/1", "location": "Bengaluru, India", "publishedAt": "2026-11-28", "descriptionPlain": "₹30 - 45 LPA + ESOPs"}]}
                if "greenhouse" in url:
                    return {"jobs": [{"title": "Backend SDE-2", "absolute_url": "https://boards.greenhouse.io/groww/jobs/2", "location": {"name": "Bangalore"}, "updated_at": "2026-11-27"}]}
                if "lever" in url and "fampay" in url:
                    return [{"text": "Android Engineer", "hostedUrl": "https://jobs.lever.co/fampay/3", "categories": {"location": "Bengaluru"}, "createdAt": 1795800000000}]
                if "yc.test" in url:
                    return [{"id": 9, "name": "Cardboard", "slug": "cardboard", "batch": "Winter 2026", "team_size": 8, "regions": ["India"], "all_locations": "Bengaluru, India", "one_liner": "Video AI", "website": "https://cardboard.in", "launched_at": 1795800000}]
                if "ashbyhq.com" in url and "cardboard" in url:
                    return {"jobs": [{"title": "Systems Engineer", "jobUrl": "https://jobs.ashbyhq.com/cardboard/7", "location": "Bengaluru, India", "publishedAt": "2026-11-29"}]}
                raise ValueError("not found")

            def fake_text(url: str):
                return '<rss><channel><item><title>Sarvam raises ₹50 Cr Seed round</title><link>https://entrackr.com/sarvam</link><pubDate>2026-11-28</pubDate></item></channel></rss>'

            res = sync_india_startups.sync_india_startups(sources, fetch_json=fake_json, fetch_text=fake_text)
            self.assertEqual(len(res["jobs"]), 4)
            self.assertEqual(len(res["funding_news"]), 1)
            self.assertTrue(any(s["Ecosystem"] == "Shark Tank India" for s in res["startups"]))

            builders = in_filter.filter_jobs(res["jobs"], founding_builder=True)
            self.assertEqual(len(builders), 2)
            self.assertEqual(len(in_filter.filter_jobs(res["jobs"], city="Bengaluru")), 4)

            digest = notify_webhooks.build_digest(
                {"as_of_date": "2026-11-29", "total_startups": 5, "shark_tank_count": 1, "total_jobs": 4, "jobs": res["jobs"], "funding_news": res["funding_news"]}
            )
            self.assertIn("India Startups Hiring", digest)

            rss_p = tdir / "feed.xml"
            updater.generate_rss_feed(res["jobs"], rss_path=rss_p)
            self.assertIn("Composio", rss_p.read_text(encoding="utf-8"))

            lh = link_checker.check_links_health(["https://stage.in"], tdir / "lh.json", probe_fn=lambda u, t: {"status": "ok", "code": 200})
            self.assertEqual(lh["summary"]["ok"], 1)

            csv_p = tdir / "India_Startups_Directory.csv"
            added = issue_ingest.ingest_india_startup(
                "### Startup Name\nSnitch\n\n### Ecosystem\nShark Tank India\n\n"
                "### Batch / Funding Round\nShark Tank S2\n\n### VC / Shark Backers\nSharks + SWC Global\n\n"
                "### City Hub\nBengaluru\n\n### Official Careers Link (https://...)\nhttps://www.snitch.co.in\n",
                csv_path=csv_p,
            )
            self.assertEqual(added["Ecosystem"], "Shark Tank India")
            with self.assertRaises(ValueError):
                issue_ingest.ingest_india_startup("### Startup Name\nSnitch\n\n### Official Careers Link (https://...)\nhttps://www.snitch.co.in\n", csv_path=csv_p)

    def test_keka_rainmatter_and_soft_404_detection(self) -> None:
        uuid_str = "56f06660-8d37-405d-b0f3-a207e65b2e00"

        def fake_keka_text(url: str) -> str:
            if "snitch.keka.com" in url:
                return f"<script>fetch('/ats/documents/{uuid_str}/careerportal/abc.html')</script>"
            if "rainmatter" in url:
                return '<a href="https://fold.money/">Fold</a><a href="https://twitter.com/zerodha">X</a>'
            return "<html>TenantNotFound</html>"

        def fake_keka_json(url: str):
            if uuid_str in url:
                return [{"id": 96773, "title": "Associate - Marketplace", "jobLocations": [{"city": "Bengaluru"}], "publishedOn": "2026-11-28", "excerpt": "₹12 - 18 LPA"}]
            return []

        snitch_jobs = sync_india_startups.fetch_keka_india(
            {"slug": "snitch", "organization": "Snitch", "ecosystem": "Shark Tank India", "city": "Bengaluru"},
            fetch_json=fake_keka_json,
            fetch_text=fake_keka_text,
        )
        self.assertEqual(len(snitch_jobs), 1)
        self.assertEqual(snitch_jobs[0]["Source"], "Keka")
        self.assertEqual(snitch_jobs[0]["Role Track"], "D2C & Marketplace Ops")
        self.assertEqual(snitch_jobs[0]["Application Link"], "https://snitch.keka.com/careers/jobdetails/96773")
        self.assertEqual(sync_india_startups.fetch_keka_india({"slug": "fake", "organization": "Fake"}, fetch_json=fake_keka_json, fetch_text=fake_keka_text), [])

        rm = sync_india_startups.fetch_rainmatter_portfolio({"enabled": True, "portfolio_url": "https://rainmatter.com/portfolio/"}, fetch_text=fake_keka_text)
        self.assertEqual(len(rm), 1)
        self.assertEqual(rm[0]["Company"], "Fold")
        self.assertEqual(rm[0]["Ecosystem"], "Zerodha Rainmatter")

        self.assertTrue(link_checker.detect_soft_404("https://x.keka.com/careers/Content/TenantNotFound.html", "<html></html>"))
        self.assertTrue(link_checker.detect_soft_404("https://x.freshteam.com/jobs", '<div class="invalid-domain-wrapper"></div>'))
        self.assertTrue(link_checker.detect_soft_404("https://x.zohorecruit.in/jobs/Careers", "<title>Page does not exist</title>"))
        self.assertEqual(link_checker.detect_soft_404("https://snitch.keka.com/careers/", "fetch('/ats/documents/123/a.html')"), "")

    def test_funding_predictor_and_meta_extraction(self) -> None:
        self.assertEqual(
            sync_india_startups.extract_funding_meta("Exclusive: Namma Yatri raises Rs 27.25 Cr led by Dell Foundation"),
            ("Namma Yatri", "Rs27.25Cr", ""),
        )
        self.assertEqual(
            sync_india_startups.extract_funding_meta("Orthopaedic healthcare startup OSSO raises Rs 2.5 Cr in extended seed round"),
            ("OSSO", "Rs2.5Cr", "Extended Seed"),
        )
        ipo = sync_india_startups.classify_funding_signal(
            "Exclusive: Battery Smart converts into public company after back-to-back fundraises",
            "Preparing for a potential IPO",
            company="Battery Smart",
        )
        self.assertEqual(ipo["event_type"], "IPO / Public Track")
        self.assertIn("Finance Controller", ipo["predicted_roles"])

        giva = sync_india_startups.classify_funding_signal(
            "GIVA raises Rs 90 Cr from BlackSoil for retail expansion",
            company="GIVA",
            amount="Rs90Cr",
        )
        self.assertEqual(giva["sector"], "D2C / Retail")
        self.assertIn("Retail Expansion Mgr", giva["predicted_roles"])

        aero = sync_india_startups.classify_funding_signal(
            "Green Aero raises $14 Mn led by Crane Ventures",
            company="Green Aero",
            amount="$14Mn",
        )
        self.assertEqual(aero["sector"], "Aero / EV / Hardware")
        self.assertTrue(aero["prep_focus"])

        news_item = sync_india_startups.classify_funding_signal(
            "Startup X announces restructuring update",
            "100 employees impacted in reorganization",
        )
        self.assertEqual(news_item["event_type"], "Ecosystem News")
        self.assertEqual(news_item["risk_signal"], "News Update (Unverified)")

        patterns = sync_india_startups.compute_funding_patterns(
            [
                {"company_hint": "Green Aero", "amount_label": "$14Mn", "round_stage": "Series A", "event_type": "Funding Round", "sector": "Aero / EV / Hardware", "predicted_roles": ["Embedded / Firmware"], "prep_focus": "Telemetry proof", "ats_status": "Pre-ATS Cold-Pitch Window"},
                {"company_hint": "Battery Smart", "amount_label": "", "round_stage": "IPO", "event_type": "IPO / Public Track", "sector": "Aero / EV / Hardware", "predicted_roles": ["Finance Controller"], "prep_focus": "Governance", "ats_status": "Pre-ATS Cold-Pitch Window"},
                {"company_hint": "Startup X", "event_type": "Layoff / Caution", "sector": "Mobility / Logistics", "predicted_roles": ["Verify Runway First"], "prep_focus": "Check burn", "ats_status": "Market Signal"},
            ],
            [{"Company": "Snitch"}, {"Company": "Sarvam"}],
        )
        self.assertEqual(patterns["total_signals"], 3)
        self.assertEqual(patterns["ipo_liquidity_count"], 1)
        self.assertEqual(patterns["caution_count"], 1)
        self.assertEqual(patterns["pre_ats_window_count"], 2)
        self.assertEqual(patterns["sector_patterns"][0]["sector"], "Aero / EV / Hardware")

    def test_velocity_history_diffing_and_spikes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            hist = Path(tmp) / "history.json"
            t0 = datetime(2026, 11, 25, 10, 0, tzinfo=timezone.utc)
            startups = [{"Company": "Sarvam AI", "Ecosystem": "VC / AI", "Open Roles": "1"}]
            jobs1 = [{"Company": "Sarvam AI", "Posted Date": "2026-11-20", "Application Link": "https://jobs.ashbyhq.com/sarvam/old"}]
            vel1, spikes1 = updater.update_velocity_history(startups, jobs1, history_path=hist, now=t0)
            self.assertEqual(spikes1, [])
            self.assertFalse(vel1["https://jobs.ashbyhq.com/sarvam/old"]["is_new_today"])

            t1 = t0 + timedelta(days=4)
            startups[0]["Open Roles"] = "3"
            jobs2 = [
                *jobs1,
                {"Company": "Sarvam AI", "Posted Date": "2026-11-29", "Application Link": "https://jobs.ashbyhq.com/sarvam/new1"},
                {"Company": "Sarvam AI", "Posted Date": "2026-11-29", "Application Link": "https://jobs.ashbyhq.com/sarvam/new2"},
            ]
            vel2, spikes2 = updater.update_velocity_history(startups, jobs2, history_path=hist, now=t1)
            self.assertFalse(vel2["https://jobs.ashbyhq.com/sarvam/old"]["is_new_today"])
            self.assertTrue(vel2["https://jobs.ashbyhq.com/sarvam/new1"]["is_new_today"])
            self.assertEqual(len(spikes2), 1)
            self.assertEqual(spikes2[0]["delta"], 2)

    def test_experience_classifier_and_new_ats_connectors(self) -> None:
        self.assertEqual(sync_india_startups.infer_experience_level("Backend Engineering Intern"), "Intern / Fresher (0-1 yr)")
        self.assertEqual(sync_india_startups.infer_experience_level("Founding Full-Stack Engineer"), "Early Career (1-3 yrs)")
        self.assertEqual(sync_india_startups.infer_experience_level("Senior Backend Engineer"), "Mid-Senior (3-6 yrs)")
        self.assertEqual(sync_india_startups.infer_experience_level("Staff Infrastructure Engineer"), "Staff / Lead (6+ yrs)")
        self.assertEqual(sync_india_startups.infer_experience_level("Product Engineer", "Requires 4+ years of Python experience"), "Mid-Senior (3-6 yrs)")

        meta = {"organization": "TestCo", "slug": "testco", "city": "Bengaluru", "ecosystem": "VC Backed"}
        wk = sync_india_startups.fetch_workable_india(
            meta,
            fetch_json=lambda u: {"jobs": [{"title": "SDE Intern", "url": "https://apply.workable.com/testco/j/1", "city": "Bengaluru", "country": "India", "published_on": "2026-12-01", "telecommuting": False}]},
        )
        self.assertEqual(len(wk), 1)
        self.assertEqual(wk[0]["Source"], "Workable")
        self.assertEqual(wk[0]["Experience"], "Intern / Fresher (0-1 yr)")

        rc = sync_india_startups.fetch_recruitee_india(
            meta,
            fetch_json=lambda u: {"offers": [{"title": "Senior Product Designer", "careers_url": "https://testco.recruitee.com/o/1", "city": "Mumbai", "country": "India", "remote": False, "hybrid": True, "created_at": "2026-12-01"}]},
        )
        self.assertEqual(len(rc), 1)
        self.assertEqual(rc[0]["Source"], "Recruitee")
        self.assertEqual(rc[0]["Work Mode"], "Hybrid")
        self.assertEqual(rc[0]["Experience"], "Mid-Senior (3-6 yrs)")

        sr = sync_india_startups.fetch_smartrecruiters_india(
            meta,
            fetch_json=lambda u: {"content": [{"id": "abc", "name": "Staff Data Engineer", "releasedDate": "2026-12-01", "location": {"city": "Hyderabad", "region": "TS", "remote": False}, "experienceLevel": {"label": "Mid-Senior level"}}]},
        )
        self.assertEqual(len(sr), 1)
        self.assertEqual(sr[0]["Source"], "SmartRecruiters")
        self.assertEqual(sr[0]["City Hub"], "Hyderabad")
        self.assertEqual(sr[0]["Experience"], "Staff / Lead (6+ yrs)")

    def test_batch1_trust_and_data_integrity(self) -> None:
        # 1. Location & Remote-US isolation
        self.assertEqual(sync_india_startups.infer_country_and_city("Remote - US"), ("US", "US / Global Hub", "Remote"))
        self.assertFalse(sync_india_startups.is_india_eligible("Remote - US", "Bengaluru", "YC India"))
        self.assertFalse(sync_india_startups.is_india_eligible("Anywhere", "Bengaluru", "VC / AI"))
        self.assertFalse(sync_india_startups.is_india_eligible("San Francisco, CA", "Bengaluru", "YC India"))
        self.assertTrue(sync_india_startups.is_india_eligible("Remote, India", "", ""))

        # 2. Missing dates -> "unknown" and Greenhouse first_published priority
        self.assertEqual(sync_india_startups._parse_date(None), "unknown")
        self.assertEqual(sync_india_startups._parse_date("bad-date"), "unknown")
        gh_jobs = sync_india_startups.fetch_greenhouse_india(
            {"slug": "demo", "organization": "Demo", "city": "Bengaluru"},
            fetch_json=lambda u: {"jobs": [{"title": "Backend Engineer", "absolute_url": "https://boards.greenhouse.io/demo/jobs/1", "location": {"name": "Bengaluru, India"}, "first_published": "2026-06-01T10:00:00Z", "updated_at": "2026-12-01T10:00:00Z"}]},
        )
        self.assertEqual(gh_jobs[0]["Posted Date"], "2026-06-01")
        self.assertEqual(gh_jobs[0]["Country"], "India")
        self.assertEqual(gh_jobs[0]["Status"], "active")

        # 3. Ashby INR currency formatting (never $...k)
        inr_comp = sync_india_startups.extract_comp_india(
            "",
            ashby_comp={"summaryComponents": [{"compensationType": "Salary", "currencyCode": "INR", "minValue": 2400000, "maxValue": 3600000}]},
        )
        self.assertEqual(inr_comp, "₹24–36 LPA")

        # 4. www prefix bug & board ownership verification
        self.assertEqual(sync_india_startups._domain_stem("https://wise.com"), "wise")
        self.assertEqual(sync_india_startups._domain_stem("https://www.workable.com"), "workable")
        ats, _, jobs = sync_india_startups._probe_india_ats(
            {"slug": "wise", "organization": "WisePay India", "website": "https://wise.com", "city": "Bengaluru"},
            fetch_json=lambda u: {"organization": {"name": "Unrelated Other Corp"}, "jobs": [{"title": "Eng", "jobUrl": "https://jobs.ashbyhq.com/wise/1", "location": "Bengaluru, India"}]} if "ashbyhq" in u else {},
        )
        self.assertEqual((ats, jobs), ("", []))

        # 5. Untrusted/unknown dates never show NEW, and removed jobs are tracked
        with tempfile.TemporaryDirectory() as tmp:
            hist = Path(tmp) / "history.json"
            t0 = datetime(2026, 12, 1, 10, 0, tzinfo=timezone.utc)
            updater.update_velocity_history(
                [{"Company": "Demo", "Open Roles": "1"}],
                [{"Company": "Demo", "Posted Date": "2026-12-01", "Application Link": "https://demo/1"}],
                history_path=hist,
                now=t0,
            )
            t1 = t0 + timedelta(hours=12)
            vel, _ = updater.update_velocity_history(
                [{"Company": "Demo", "Open Roles": "2"}],
                [
                    {"Company": "Demo", "Posted Date": "unknown", "Application Link": "https://demo/unknown"},
                    {"Company": "Demo", "Posted Date": "2026-10-01", "Application Link": "https://demo/stale"},
                ],
                history_path=hist,
                now=t1,
            )
            self.assertFalse(vel["https://demo/unknown"]["is_new_today"])
            self.assertFalse(vel["https://demo/stale"]["is_new_today"])
            import json as _json
            saved_h = _json.loads(hist.read_text(encoding="utf-8"))
            self.assertEqual(saved_h["removed_count"], 1)

        self.assertEqual(sync_india_startups.infer_experience_level("Product Engineer"), "Unspecified")
        self.assertEqual(sync_india_startups.classify_role_track("Solutions Architect"), "GTM & Growth")
        self.assertEqual(sync_india_startups.classify_role_track("Developer Advocate"), "GTM & Growth")
        self.assertEqual(sync_india_startups.classify_role_track("Forward Deployed Engineer"), "GTM & Growth")
        self.assertEqual(sync_india_startups.classify_role_track("Software Developer"), "Product & Full-Stack")
        self.assertEqual(sync_india_startups.classify_role_track("Data Analyst"), "Systems & Infra")

        rm_html = (
            '<ul><li class="portfolio-card"><img src="/screenshots/fintech/actlogica.webp"/>'
            '<h5 class="title"><a href="https://actlogica.com/" class="link">Actlogica</a></h5>'
            '<p class="description">Scalable tech infra for wealth managers.</p></li></ul>'
        )
        rm = sync_india_startups.fetch_rainmatter_portfolio({"enabled": True}, fetch_text=lambda u: rm_html)
        self.assertEqual(len(rm), 1)
        self.assertEqual(rm[0]["Industry"], "Fintech")
        self.assertEqual(rm[0]["One-Liner"], "Scalable tech infra for wealth managers.")
        self.assertEqual(rm[0]["Career Link"], "")
        self.assertEqual(rm[0]["Website"], "https://actlogica.com/")

        with tempfile.TemporaryDirectory() as tmp:
            fdir = Path(tmp) / "feeds"
            sample_jobs = [
                {"Company": "Sarvam AI", "Role/Title": "AI Engineer", "Role Track": "AI / ML & Agents", "Experience": "Early Career (1-3 yrs)", "City Hub": "Bengaluru", "Country": "India", "Work Mode": "Onsite", "Ecosystem": "VC / AI", "Stage": "Series A", "VC Backers": "Peak XV", "Team Size": "65", "Salary / ESOPs": "", "Posted Date": "2026-12-01", "Application Link": "https://jobs.ashbyhq.com/sarvam/1"},
                {"Company": "Composio", "Role/Title": "Backend Intern", "Role Track": "Systems & Infra", "Experience": "Intern / Fresher (0-1 yr)", "City Hub": "Remote India", "Country": "India", "Work Mode": "Remote", "Ecosystem": "VC / AI", "Stage": "Seed", "VC Backers": "Elevation", "Team Size": "28", "Salary / ESOPs": "", "Posted Date": "2026-12-02", "Application Link": "https://jobs.ashbyhq.com/composio/2"},
            ]
            written = updater.generate_cohort_rss_feeds(sample_jobs, feeds_dir=fdir)
            self.assertEqual(len(written), 8)
            self.assertIn("Sarvam AI", (fdir / "ai-ml.xml").read_text(encoding="utf-8"))
            self.assertIn("Backend Intern", (fdir / "fresher-intern.xml").read_text(encoding="utf-8"))
            filtered_digest = notify_webhooks.build_digest({"as_of_date": "2026-12-02", "total_startups": 2, "shark_tank_count": 0, "jobs": sample_jobs}, city="Bengaluru")
            self.assertIn("Sarvam AI", filtered_digest)
            self.assertNotIn("Composio", filtered_digest)

        getro_html = (
            '<script id="__NEXT_DATA__" type="application/json">'
            '{"props":{"pageProps":{"initialState":{"jobs":{"found":['
            '{"title":"Solutions Engineer","url":"https://unboxrobotics.keka.com/careers/jobdetails/1","locations":["Pune, Maharashtra, India"],"organization":{"name":"Unbox Robotics","stage":"series_a"}},'
            '{"title":"LinkedIn Aggregator Role","url":"https://in.linkedin.com/jobs/view/123","locations":["Bengaluru, India"],"organization":{"name":"Credgenics","stage":"series_b"}},'
            '{"title":"US Sales Lead","url":"https://example.com/us-job","locations":["San Francisco, CA"],"organization":{"name":"USCo","stage":"series_b"}}'
            ']}}}}}</script>'
        )
        vc_jobs = sync_india_startups.fetch_getro_vc_india(
            {"vc_name": "3one4 Capital", "url": "https://3one4capital.getro.com/jobs"},
            fetch_text=lambda u: getro_html,
        )
        self.assertEqual(len(vc_jobs), 1)
        self.assertEqual(vc_jobs[0]["Company"], "Unbox Robotics")
        self.assertEqual(vc_jobs[0]["Stage"], "Series A")
        self.assertEqual(vc_jobs[0]["City Hub"], "Pune")
        self.assertEqual(vc_jobs[0]["Posted Date"], "unknown")
        self.assertEqual(vc_jobs[0]["Source"], "VC Board (3one4 Capital)")

        meta = {"organization": "TestCo", "slug": "testco", "city": "Bengaluru", "ecosystem": "VC Backed"}
        rp = sync_india_startups.fetch_rippling_india(
            meta,
            fetch_json=lambda u: {"items": [{"name": "AI Engineer", "url": "https://ats.rippling.com/testco/jobs/1", "workLocation": {"city": "Bengaluru", "country": "India"}, "createdAt": "2026-12-03"}]},
        )
        self.assertEqual(len(rp), 1)
        self.assertEqual(rp[0]["Source"], "Rippling")
        self.assertEqual(rp[0]["City Hub"], "Bengaluru")

        pp = sync_india_startups.fetch_pinpoint_india(
            meta,
            fetch_json=lambda u: {"data": [{"title": "Product Designer", "url": "https://testco.pinpointhq.com/postings/1", "location": {"name": "Mumbai, India"}, "workplace_type": "hybrid", "created_at": "2026-12-02"}]},
        )
        self.assertEqual(len(pp), 1)
        self.assertEqual(pp[0]["Source"], "Pinpoint")
        self.assertEqual(pp[0]["Work Mode"], "Hybrid")

        jld_html = (
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","@type":"JobPosting","title":"Backend Engineer","url":"https://testco.in/jobs/be","datePosted":"2026-12-01","jobLocation":{"@type":"Place","address":{"addressLocality":"Hyderabad","addressCountry":"IN"}}}'
            '</script>'
        )
        jld = sync_india_startups.fetch_jsonld_careers(
            {"organization": "TestCo", "career_url": "https://testco.in/careers", "city": "Hyderabad"},
            fetch_text=lambda u: jld_html,
        )
        self.assertEqual(len(jld), 1)
        self.assertEqual(jld[0]["Source"], "JSON-LD Careers")
        self.assertEqual(jld[0]["City Hub"], "Hyderabad")

    def test_generated_csv_presence(self) -> None:
        if updater.STARTUPS_CSV.exists():
            self.assertGreater(len(updater.load_csv(updater.STARTUPS_CSV)), 25)
        if updater.JOBS_CSV.exists():
            self.assertGreater(len(updater.load_csv(updater.JOBS_CSV)), 25)


if __name__ == "__main__":
    unittest.main()
