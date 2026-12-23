# Blog_data

A central hub for my technical articles, study notes, and presentation resources covering **Snowflake**, **SQL Server**, **Azure/AWS**, **dbt**, and **AI Engineering**.

This repository automatically pulls my latest posts from [Medium (@wondts)](https://medium.com/@wondts) via a daily GitHub Action.

---

## Latest Medium Articles
## Recommended from the Archive

<!-- RELATED-POSTS:START -->
- [Snowflake Data movement Policies are now in GA](https://medium.com/@wondts/snowflake-data-movement-policies-are-now-in-ga-6cf27c8241f2?source=rss-ddd2e99cf804------2) — *2026-08-24*
- [Snowflake CoWork](https://medium.com/@wondts/snowflake-cowork-dad3e114e847?source=rss-ddd2e99cf804------2) — *2026-07-18*
- [Adaptive Compute](https://medium.com/@wondts/adaptive-compute-409bfad6062c?source=rss-ddd2e99cf804------2) — *2026-06-20*
<!-- RELATED-POSTS:END -->
<!-- MEDIUM-POSTS:START -->
- [Snowflake in 2026: More Building](https://medium.com/@wondts/snowflake-in-2026-more-building-6cc6d52367b6?source=rss-ddd2e99cf804------2) — *2026-12-23*
- [I Built an AI Agent That Finds What’s Costing You Money in Snowflake, and Fixes It Only After I…](https://medium.com/@wondts/i-built-an-ai-agent-that-finds-whats-costing-you-money-in-snowflake-and-fixes-it-only-after-i-adad6acba465?source=rss-ddd2e99cf804------2) — *2026-12-16*
- [Snowflake Query Optimization: A Production-Ready AI Tool for Cost Reduction](https://medium.com/@wondts/snowflake-query-optimization-a-production-ready-ai-tool-for-cost-reduction-ca6cbf3a22d9?source=rss-ddd2e99cf804------2) — *2026-11-27*
- [Introducing DataOps Agent Mesh: Autonomous Infrastructure Remediation with Human Oversight](https://medium.com/@wondts/introducing-dataops-agent-mesh-autonomous-infrastructure-remediation-with-human-oversight-6ef47508ae44?source=rss-ddd2e99cf804------2) — *2026-10-08*
- [Snowpipe Streaming: Partitioned Apache Iceberg tables (General availability)](https://medium.com/@wondts/snowpipe-streaming-partitioned-apache-iceberg-tables-general-availability-6ba7c0833027?source=rss-ddd2e99cf804------2) — *2026-09-27*
<!-- MEDIUM-POSTS:END -->

---

## Included Resources

- **`DP-800 exam Prep-Microsoft SQL Server AI Developer.pdf`** — Study notes and exam prep guide for Microsoft DP-800.
- **`Snowflake Optimization - Diagnostics, Remediation...`** — Guide covering Snowflake performance tuning, diagnostics, and remediation.
- **`Snowflake_Configuration (1).pptx`** — Slide deck on Snowflake configuration and best practices.
- **`posts.json`** — Auto-generated JSON feed of my latest Medium posts (updated daily).
- **`update_blog.py`** — Python script that parses the Medium RSS feed, updates `posts.json`, and refreshes this `README.md`.

---

## How the Automation Works

A scheduled GitHub Action (`.github/workflows/update-medium.yml`) runs daily at **00:00 UTC** (6:00 PM CST / 7:00 PM CDT):
1. Executes `python update_blog.py` to fetch the latest articles from `https://medium.com/feed/@wondts`.
2. Writes the structured output to `posts.json`.
3. Updates the **Latest Medium Articles** section above between the marker comments.
4. Commits and pushes changes automatically if new posts are found.

You can also trigger an update manually anytime from the **Actions** tab → **Update Medium Posts** → **Run workflow**.

---

## Connect

- **Medium:** [@wondts](https://medium.com/@wondts)
- **GitHub:** [wondisha](https://github.com/wondisha)
- **Live Site:** [wondisha.github.io/Blog_data](https://wondisha.github.io/Blog_data/)
