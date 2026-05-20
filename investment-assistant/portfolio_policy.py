from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Guardrails:
    target_capital_eur: float = 1000.0
    cash_floor_eur: float = 500.0
    preferred_cash_floor_eur: float = 1500.0
    max_weekly_risky_investment_eur: float = 150.0
    max_single_asset_weight: float = 0.35
    allow_leverage: bool = False
    allow_cfd: bool = False
    allow_short_selling: bool = False
    require_user_confirmation: bool = True


MACRO_FUNDAMENTAL_RULES = [
    "Cash-flow safety comes before return seeking.",
    "Macro trend and fundamentals must be checked before technical timing.",
    "Technical indicators can only adjust timing or position size.",
    "Prefer diversified, low-cost, liquid instruments.",
    "Do not average down concentrated commodity or sector exposure without a fresh fundamental thesis.",
    "Real-money trades require explicit user confirmation.",
]


INITIAL_1000_EUR_POLICY = {
    "liquid_low_risk": 600,
    "global_diversified_equity": 300,
    "satellite_or_thematic": 100,
}


def describe_policy() -> str:
    guardrails = Guardrails()
    lines = [
        "Investment assistant policy",
        "",
        f"Target capital: {guardrails.target_capital_eur:.0f} EUR",
        f"Hard cash floor: {guardrails.cash_floor_eur:.0f} EUR",
        f"Preferred cash floor: {guardrails.preferred_cash_floor_eur:.0f} EUR",
        "",
        "Initial 1000 EUR split:",
    ]

    for bucket, amount in INITIAL_1000_EUR_POLICY.items():
        lines.append(f"- {bucket}: {amount} EUR")

    lines.extend(["", "Rules:"])
    for rule in MACRO_FUNDAMENTAL_RULES:
        lines.append(f"- {rule}")

    return "\n".join(lines)


if __name__ == "__main__":
    print(describe_policy())
