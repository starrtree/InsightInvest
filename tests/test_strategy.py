from insightinvest.strategy import InvestorProfile, suggest_strategy


def test_suggest_strategy_medium_risk() -> None:
    profile = InvestorProfile(
        monthly_income=8000,
        monthly_expenses=5000,
        current_savings=20000,
        risk_tolerance="medium",
        years_to_goal=10,
    )
    suggestion = suggest_strategy(profile)
    assert suggestion.monthly_investable_cash == 2100
    assert suggestion.stock_allocation_pct == 60.0
    assert suggestion.bond_allocation_pct == 35.0


def test_suggest_strategy_short_goal_reduces_stocks() -> None:
    profile = InvestorProfile(
        monthly_income=6000,
        monthly_expenses=3500,
        current_savings=5000,
        risk_tolerance="high",
        years_to_goal=2,
    )
    suggestion = suggest_strategy(profile)
    assert suggestion.stock_allocation_pct == 60.0
    assert suggestion.bond_allocation_pct == 35.0
