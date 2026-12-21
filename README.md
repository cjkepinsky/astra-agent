# Astra Agent

A small portfolio of offline automation prototypes built with Python and Playwright.

> These are demonstrations, not a deployed autonomous agent. All sample data is synthetic. The examples do not contact ticketing, commerce, CRM, advertising, or other external systems.

## Demos

- **Offline ticket monitor** — a local UI simulation with a Playwright check for state updates, pause/resume, responsive layouts, JavaScript errors, and unexpected network requests. It does not monitor real tickets.
- **Synthetic import reports** — reads small XML fixtures, applies price and catalog checks, then creates two HTML reports. No external system is updated.
- **Campaign copy validator** — checks expected city-name replacements in text and URLs and writes a CSV with the findings.

Each demo and its inputs are under [demos/](demos/).

## Run locally

Requires Python 3.9 or newer.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium

python demos/offline-ticket-monitor/check_demo.py
python demos/synthetic-import-reports/generate_reports.py
python demos/campaign-copy-validator/validate_replacements.py
```

The report generator and validator write their sample outputs beside their source files.

No credentials or real customer data are included. No license file is provided.
