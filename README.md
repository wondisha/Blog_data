# Blog_data

A central hub for my technical articles, study notes, and presentation resources covering **Snowflake**, **SQL Server**, **Azure/AWS**, **dbt**, and **AI Engineering**.

This repository automatically pulls my latest posts from [Medium (@wondts)](https://medium.com/@wondts) via a daily GitHub Action.

---

## Latest Medium Articles

<!-- MEDIUM-POSTS:START -->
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
