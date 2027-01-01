from src.portfolio_policy import evaluate_policy


def test_old_exploration_cap_and_holding_count_do_not_block():
    result = evaluate_policy({
        "household_defensive_cash_jpy": 600000,
        "exploration_new_capital_cost_jpy": 643000,
        "exploration_ratio": 0.058,
        "satellite_core_ratio": 0.72,
        "lifestyle_benefit_ratio": 0.17,
        "tactical_cash_ratio": 0.052,
        "expected_return_definition": "geometric_cagr",
        "holding_count": 28,
    })
    assert "freeze_new_exploration_buys" not in result["blocks"]
    assert result["actionable"] is True
    assert result["analysis_allowed"] is True
    assert result["execution_authorized"] is False
    assert "exploration_ratio_observed" in result["observations"]
    assert "holding_count_observed_no_fixed_target" in result["observations"]


def test_defensive_cash_is_not_tactical_cash():
    result = evaluate_policy({
        "household_defensive_cash_jpy": 400000,
        "exploration_new_capital_cost_jpy": 100000,
        "satellite_core_ratio": 0.72,
        "lifestyle_benefit_ratio": 0.18,
        "exploration_ratio": 0.03,
        "tactical_cash_ratio": 0.07,
        "expected_return_definition": "arithmetic_expected_return",
    })
    assert "household_defensive_cash_below_minimum" in result["blocks"]


def test_sale_to_cash_does_not_require_replacement_but_tax_requires_account():
    result = evaluate_policy({
        "household_defensive_cash_jpy": 600000,
        "exploration_new_capital_cost_jpy": 100000,
        "proposed_sell": True,
        "expected_return_definition": "geometric_cagr",
    })
    assert "withhold_tax_adjusted_sell_conclusion" in result["blocks"]
    assert "tax_adjusted_switch_benefit_required" not in result["blocks"]
    switch = evaluate_policy({"household_defensive_cash_jpy": 600000, "proposed_switch": True, "account_type": "taxable"})
    assert "tax_adjusted_switch_benefit_required" in switch["blocks"]


def test_prevent_double_volatility_drag():
    result = evaluate_policy({
        "household_defensive_cash_jpy": 600000,
        "exploration_new_capital_cost_jpy": 100000,
        "expected_return_definition": "geometric_cagr",
        "apply_volatility_drag": True,
    })
    assert "prevent_double_volatility_drag_adjustment" in result["blocks"]


def test_unknown_reserve_not_zero_and_analysis_continues():
    result = evaluate_policy({})
    assert "household_defensive_cash_unverified" in result["warnings"]
    assert "household_defensive_cash_below_minimum" not in result["blocks"]
    assert result["analysis_allowed"] and not result["execution_authorized"]
