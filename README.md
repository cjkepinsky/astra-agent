# Astra Agent

A portfolio of offline automation examples and agent-operating artifacts.

> These are demonstrations, not a deployed autonomous agent. All demo inputs are synthetic; examples make no calls to external customer systems.

## Agent design artifacts

The [agent/](agent/) folder contains privacy-safe examples of:

- [AGENTS.example.md](agent/AGENTS.example.md) — authority, privacy, verification, and state-management rules.
- [STAN.example.md](agent/STAN.example.md) — a fully synthetic state snapshot and decision trail.
- [NOC.example.md](agent/NOC.example.md) — a generic one-time local runbook.

These are purpose-written portfolio examples, not copies of private operational files. They contain no real customer, account, task, or financial details.

## Offline demos

- **Ticket monitor simulation** — local UI plus a Playwright check for state changes, alerts, playback, responsive layouts, JavaScript errors, and network requests. It does not monitor real tickets.
- **Synthetic import reports** — parses small XML fixtures, applies price and catalog checks, and generates two HTML reports without updating an external system.
- **Campaign copy validator** — checks expected city-name replacements in text and URLs and writes a CSV report.

## Run locally

Requires Python 3.9 or newer.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium

python demos/offline-ticket-monitor/check_demo.py
python demos/synthetic-import-reports/generate_reports.py
python demos/campaign-copy-validator/validate_replacements.py
```

The report generator and validator write sample outputs beside their source files.

## License

This repository uses the custom [Recruitment Evaluation License](LICENSE). It permits use only to assess the repository author for a specific employment or contracting opportunity. It is not an open-source license and does not permit production or unrelated reuse. GitHub's platform terms separately govern platform features such as viewing and forking.
