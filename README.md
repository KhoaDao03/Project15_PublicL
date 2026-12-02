# Project15 — Trading Dashboard Showcase

A read-only portfolio demo of a trading analytics interface, built with Python,
FastAPI and plain HTML, CSS and JavaScript. All bundled demo data is generated
locally and fictional. It does not represent actual trades or investment results.

## Pages

- `/` — Paper Trading market dashboard: performance summaries, separate crypto
  and commodity records, market details and trade history.
- `/performance` — Performance calendar with daily and weekly totals, market
  filters, intraday P&L chart and CSV exports.

Both pages use a dark green theme, responsive tables and automatic data refresh
that preserves user selections. Results are scaled to one original contract per
trade. There are no trading controls or order-submission endpoints.

## Run locally

Requires Python 3.12 and an installed timezone database (for example, Ubuntu's
`tzdata` package).

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python run_demo.py
```

Open http://127.0.0.1:8080/ and http://127.0.0.1:8080/performance.
The demo creates 45 days of deterministic synthetic trades for 13 markets in
ignored `demo_data/`. It refreshes the demo snapshot timestamp every five seconds;
prices and trades are illustrative, not a simulated live exchange. Restart the
demo to regenerate dates relative to the current day. Live confidence and contract
quotes are unavailable because the demo has no market-data connection.

## Architecture

```text
Synthetic fixture generator → local JSON → read-only FastAPI → browser
```

- `public_site.py`: two HTML pages, explicit static assets and four read-only APIs.
- `public_performance.py`: fee-aware P&L aggregation, New York dates and intraday series.
- `public_static/`: interface, charts, calendar, styles and brand assets.
- `run_demo.py`: synthetic fixture generator and localhost development runner.
- `tests/`: isolated route, fixture and accounting smoke checks.

The APIs are `/api/view`, `/api/performance`, `/api/history/{asset}` and
`/api/intraday?day=YYYY-MM-DD`. Page requests use one-contract normalization.
Browser updates poll about once per second; aggregate results are cached briefly.
History reads have size and concurrency bounds. Write methods are rejected.

## Validation

Install the optional test dependency, then run:

```bash
.venv/bin/pip install httpx
.venv/bin/python -m unittest discover -s tests -v
```

## Sharing

This is a standalone showcase with its own Git history. It contains only source,
brand assets and synthetic-data generation code. Keep generated data, virtual
environments, machine configuration and credentials out of commits. This repository
is prepared for review and publication; creating it locally does not publish a site
or GitHub repository. The demo server binds only to localhost.

Strategy inspiration: [@PNWCoastOff-Grid](https://www.youtube.com/@PNWCoastOff-Grid).
The generated results are fictional and make no claim about that strategy's returns.
For educational purposes.
