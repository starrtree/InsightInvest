from __future__ import annotations

from pydantic import BaseModel, Field


class InvestorProfile(BaseModel):
    monthly_income: float = Field(gt=0)
    monthly_expenses: float = Field(ge=0)
    current_savings: float = Field(ge=0)
    risk_tolerance: str = Field(pattern="^(low|medium|high)$")
    years_to_goal: int = Field(gt=0)


class StrategySuggestion(BaseModel):
    emergency_fund_target: float
    monthly_investable_cash: float
    stock_allocation_pct: float
    bond_allocation_pct: float
    alternatives_pct: float
    notes: list[str]


def _allocation_by_risk(risk_tolerance: str) -> tuple[float, float, float]:
    if risk_tolerance == "low":
        return 0.35, 0.60, 0.05
    if risk_tolerance == "medium":
        return 0.60, 0.35, 0.05
    return 0.80, 0.15, 0.05


def suggest_strategy(profile: InvestorProfile) -> StrategySuggestion:
    monthly_surplus = max(profile.monthly_income - profile.monthly_expenses, 0)
    emergency_months = 6 if profile.risk_tolerance == "low" else 4
    emergency_fund_target = profile.monthly_expenses * emergency_months

    stock, bonds, alternatives = _allocation_by_risk(profile.risk_tolerance)
    if profile.years_to_goal <= 3:
        stock = max(stock - 0.20, 0.20)
        bonds = min(bonds + 0.20, 0.75)

    notes = [
        "This is educational guidance, not investment advice.",
        "Rebalance quarterly and increase savings rate after raises.",
    ]

    return StrategySuggestion(
        emergency_fund_target=round(emergency_fund_target, 2),
        monthly_investable_cash=round(monthly_surplus * 0.7, 2),
        stock_allocation_pct=round(stock * 100, 1),
        bond_allocation_pct=round(bonds * 100, 1),
        alternatives_pct=round(alternatives * 100, 1),
        notes=notes,
    )
