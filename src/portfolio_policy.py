from __future__ import annotations

import json
from pathlib import Path
from typing import Any

VERSION = "2.1.0"
DEFAULT_POLICY = Path("config/portfolio_policy_v2_0.json")


def load_policy(path: str | Path = DEFAULT_POLICY) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def evaluate_policy(state: dict[str, Any], policy: dict[str, Any] | None = None) -> dict[str, Any]:
    """Evaluate allocation guardrails without creating automatic trade orders.

    Expected state keys are optional. Missing inputs produce warnings rather than
    fabricated conclusions. Ratios should be expressed as decimals.
    """
    p = policy or load_policy()
    warnings: list[str] = []
    blocks: list[str] = []
    observations: list[str] = []

    defensive = state.get("household_defensive_cash_jpy")
    min_defensive = float(p["capital_buckets"]["household_defensive_cash"]["minimum_jpy"])
    if defensive is None:
        warnings.append("household_defensive_cash_unverified")
        blocks.append("reserve_unverified_for_new_capital")
    elif float(defensive) < min_defensive:
        blocks.append("household_defensive_cash_below_minimum")
    # Allocation, sleeve and count observations are descriptive, never constraints.
    for sleeve in ("satellite_core", "lifestyle_benefit", "exploration", "tactical_cash"):
        ratio = state.get(f"{sleeve}_ratio")
        if ratio is not None:
            observations.append(f"{sleeve}_ratio_observed")
    if state.get("holding_count") is not None:
        observations.append("holding_count_observed_no_fixed_target")
    if state.get("proposed_sell") or state.get("proposed_switch"):
        if not state.get("account_type"):
            blocks.append("withhold_tax_adjusted_sell_conclusion")
    if state.get("proposed_switch") and state.get("tax_adjusted_switch_benefit") is None:
        blocks.append("tax_adjusted_switch_benefit_required")

    definition = state.get("expected_return_definition")
    if definition not in p["return_model"]["allowed_definitions"]:
        warnings.append("expected_return_definition_missing_or_invalid")

    if state.get("apply_volatility_drag") and definition == "geometric_cagr":
        blocks.append("prevent_double_volatility_drag_adjustment")

    return {
        "policy_version": VERSION,
        "trade_orders_created": False,
        "actionable": not blocks,
        "analysis_allowed": True,
        "execution_authorized": False,
        "blocks": blocks,
        "warnings": warnings,
        "observations": observations,
    }
