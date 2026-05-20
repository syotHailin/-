# Investment Assistant

Local research workspace for a cautious, fundamentals-first investment assistant.

## Installed Core

- PyPortfolioOpt: open-source portfolio optimization library.
- yfinance: market data access for research and watchlists.

PyPortfolioOpt is used only as an allocation helper. It should not be treated as a trading signal engine or given permission to trade automatically.

## Decision Principles

1. Protect cash flow first. No investment should push projected cash below the safety floor.
2. Macro and fundamentals must pass before technical signals matter.
3. Technical analysis is only a timing and risk-control aid.
4. Avoid leverage, CFDs, short selling, and concentrated thematic bets for the first 1000 EUR plan.
5. Any real-money trade requires explicit user confirmation.

## Macro And Fundamental Checklist

Before recommending an allocation, check:

- Cash-flow runway and known liabilities.
- Interest-rate direction and central-bank policy.
- Inflation trend and real yields.
- EUR/USD or relevant currency exposure.
- Broad equity valuation and earnings trend.
- Asset-specific fundamentals: expense ratio, domicile, liquidity, diversification, holdings, and distribution policy.
- Tax and account constraints for a Spain-based resident.

## Run

From the workspace root:

```powershell
.\.venv\Scripts\python.exe .\investment-assistant\portfolio_policy.py
```

