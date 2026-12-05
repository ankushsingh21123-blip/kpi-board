# KPI Board

Business-analytics service built on SQL. An in-memory SQLite database holds 600 synthetic orders; the API answers with aggregate queries: headline KPIs, monthly revenue with month-over-month growth, revenue share by region or product, and the effect of discounts.

- `core/db.py` schema, index and seeded synthetic data
- `core/kpi.py` the SQL queries (dimension names are whitelisted, never interpolated from input)
- `api/index.py` JSON API: `/api/headline`, `/api/monthly`, `/api/breakdown?by=region|product`, `/api/discounts`
- `public/index.html` dashboard page
- `tests/` 6 unit tests: `python -m unittest discover -s tests`

The data is synthetic, so numbers only show the queries work, not a real business. AI assistance was used while building this project.

Deployed on Vercel (Python serverless API + static page).
