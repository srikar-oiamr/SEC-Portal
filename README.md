---
title: SEC EDGAR x Zacks CP Financial Portal
emoji: 📊
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# OIAMR — SEC EDGAR × Zacks CP Financial Portal

**Option Insights Markets and Research** — Excel-only, on-demand SEC EDGAR financial & filing explorer across **8,733 Zacks CP tickers** (`US` default in UI), with zero local disk report caching. Every Excel download streams directly to your browser in memory (`io.BytesIO`).

## Features
- **Zacks CP Universe (`data/zacks_cp.xlsx`)**: Fast paginated search and filtering across **8,733 tickers** (NASDAQ, NYSE, NYSE MKT, OTC; UI defaults to **US** while allowing any country filter), with optional in-memory `.xlsx` / `.csv` upload hot-swap.
- **Live SEC EDGAR Data (`sec_client.py`)**:
  - `company_tickers_exchange.json` CIK mapping
  - `companyfacts` XBRL multi-year annual fundamentals & cash flow / share buybacks (`10-K`, `20-F`, `40-F`)
  - `submissions` filing history, decoded `8-K` material event item codes, `SC 13D/13G`, and `Form 144`
  - On-demand `Form 4` XML insider transaction parsing and `10-K` Item 1A Risk Factor extraction
- **Styled 9-Sheet Excel Stream (`generate_excel.py`)**:
  - Preserves the exact 5 styled sheets (`Financial History`, `Regional Breakdown`, `Segment Breakdown`, `Milestone Timeline`, `Major Risks`)
  - Adds SEC Portal sheets (`Company Profile`, `Share Buybacks & Capital`, `SEC Filings & 8-K Events`, `Insiders & Major Holders`)

## Run Locally
```powershell
.\.venv\Scripts\python.exe server.py
```
Open `http://127.0.0.1:7860` (or set `$env:PORT = "5000"` and `$env:SEC_USER_AGENT = "YourApp you@domain.com"`).
