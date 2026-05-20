# eToro Investment Assistant

A local, cautious investment assistant workspace for a Spain-based investor.

This project is designed to start in read-only advisory mode:

- protect short-term cash flow before investing;
- analyze macro trends and fundamentals before technical signals;
- use portfolio optimization only as an allocation helper;
- notify the user before any trade;
- avoid leverage, CFDs, short selling, and unchecked automation.

## Current Status

Implemented:

- local policy and guardrails;
- initial 1000 EUR allocation framework;
- PyPortfolioOpt and yfinance environment;
- first-stage rule: analysis and notification only, no automatic trading.

Planned:

- cash-flow module;
- eToro read-only API client;
- macro and fundamental scoring;
- Telegram or email notifications;
- optional second-stage trade execution after user confirmation.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\investment-assistant\portfolio_policy.py
```

## Safety

Do not commit `.env`, API keys, passwords, brokerage credentials, or personal account credentials.

