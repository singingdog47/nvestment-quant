import json
from pathlib import Path

from mobile_brief import build_mobile_brief


def _public_fixture(root: Path) -> None:
    (root / "data/regime").mkdir(parents=True)
    (root / "data/alerts").mkdir(parents=True)
    (root / "data/supply_demand").mkdir(parents=True)
    (root / "data/decision_context_latest.json").write_text(
        json.dumps({
            "quality": {"actionable": True, "quality_score": 0.745},
            "policy_guardrails": {"decision_gate": "OPEN_FOR_ANALYSIS"},
        }),
        encoding="utf-8",
    )
    (root / "data/quality_report.json").write_text(
        json.dumps({"universe_count": 9584, "scored_count": 5364, "price_missing_rate": 0.094}),
        encoding="utf-8",
    )
    (root / "data/regime/market_regime_latest.json").write_text(
        json.dumps({
            "regime_label": "CONSTRUCTIVE",
            "regime_score": 67.8,
            "actionable": True,
            "components": {"liquidity": 37.2},
            "evidence": {"vix": 15.1},
        }),
        encoding="utf-8",
    )
    (root / "data/regime/market_regime_history.csv").write_text(
        "generated_at,score,label,component_trend,component_stress,component_participation,component_liquidity,component_positioning\n"
        "2026-08-23,67.8,CONSTRUCTIVE,80,84,56,43,48\n"
        "2026-08-24,67.7,CONSTRUCTIVE,82,84,57,37,48\n",
        encoding="utf-8",
    )
    (root / "data/alerts/alerts_latest.json").write_text(
        json.dumps({"highest_severity": "WATCH", "alerts": [{"severity": "WATCH", "title": "Market liquidity is soft"}]}),
        encoding="utf-8",
    )
    (root / "data/supply_demand/supply_demand_summary_latest.json").write_text(
        json.dumps({
            "data_status": "partial",
            "coverage": {
                "free_float_ratio": 0.75,
                "short_interest": 0.25,
                "current_vs_average_volume": 1.0,
            },
            "notable_contexts": [{
                "market": "JP",
                "ticker": "6965.T",
                "name": "Hamamatsu Photonics",
                "context_flags": "TIGHT_FLOAT|VOLUME_EXPANSION",
            }],
        }),
        encoding="utf-8",
    )
    (root / "data/screening_latest.csv").write_text(
        "market,market_rank,name,ticker,theme,research_status,daily_change\n"
        "JP,1,Mito Securities,8622.T,Financials,research_candidate,unchanged\n"
        "JP,2,Akatsuki,3932.T,Other,research_candidate,unchanged\n"
        "US,1,Carter Bankshares,CARE,Financials,research_candidate,unchanged\n"
        "US,2,DHT,DHT,Shipping,research_candidate,unchanged\n",
        encoding="utf-8",
    )
    (root / "data/daily_report.md").write_text(
        "## Theme distribution in unfiltered score leaders\n\n"
        "| Market | Theme | Names in top 20 |\n|---|---|---:|\n"
        "| JP | Financials | 7 |\n| JP | Other | 13 |\n"
        "| US | Financials | 7 |\n| US | Shipping | 5 |\n| US | Other | 8 |\n",
        encoding="utf-8",
    )


def test_mobile_brief_tells_a_market_story(tmp_path: Path) -> None:
    _public_fixture(tmp_path)
    public_path, private_path = build_mobile_brief(tmp_path)
    text = public_path.read_text(encoding="utf-8")
    assert "3分で読む結論" in text
    assert "流動性が前回より低下" in text
    assert "今日の戦略" in text
    assert "Financialsが7銘柄" in text
    assert "Mito Securities" in text
    assert "個別銘柄の需給" in text
    assert "浮動株比率カバレッジは75.0%" in text
    assert "Hamamatsu Photonics（TIGHT_FLOAT|VOLUME_EXPANSION）" in text
    assert private_path is None


def test_mobile_brief_holds_orders_when_regime_is_not_actionable(tmp_path: Path) -> None:
    _public_fixture(tmp_path)
    regime_path = tmp_path / "data/regime/market_regime_latest.json"
    regime = json.loads(regime_path.read_text(encoding="utf-8"))
    regime["actionable"] = False
    regime_path.write_text(json.dumps(regime), encoding="utf-8")
    public_path, _ = build_mobile_brief(tmp_path)
    text = public_path.read_text(encoding="utf-8")
    assert "市場レジームの重要データが不足" in text
    assert "信用・金融環境の未確認部分は該当する結論の確度に反映" in text


def test_mobile_brief_surfaces_sq_as_execution_only(tmp_path: Path) -> None:
    _public_fixture(tmp_path)
    regime_path = tmp_path / "data/regime/market_regime_latest.json"
    regime = json.loads(regime_path.read_text(encoding="utf-8"))
    regime["execution_overlay"] = {
        "sq": {
            "active": True,
            "next_major_sq_date": "2026-09-11",
            "days_to_sq": 3,
            "execution_caution_points": 7.2,
            "caution_cap_points": 15,
            "confidence": 0.85,
            "data_status": "ok",
            "directional_bias": "UNDETERMINED",
        }
    }
    regime_path.write_text(json.dumps(regime), encoding="utf-8")
    public_path, _ = build_mobile_brief(tmp_path)
    text = public_path.read_text(encoding="utf-8")
    assert "SQ・短期需給" in text
    assert "メジャーSQ（2026-09-11）まで3日" in text
    assert "執行警戒度は7.2/15" in text
    assert "銘柄ランキング、ファンダメンタルズ評価、投資仮説は変更しません" in text
    assert "成行を避け" in text


def test_private_portfolio_story_never_leaks_to_public(tmp_path: Path) -> None:
    _public_fixture(tmp_path)
    risk_dir = tmp_path / ".private/portfolio_risk"
    risk_dir.mkdir(parents=True)
    (risk_dir / "portfolio_risk_latest.json").write_text(
        json.dumps({
            "portfolio": {
                "holdings": 30,
                "metrics": {"beta": 0.91, "annualized_volatility": 0.18, "var_1d": 0.021, "cvar_1d": 0.032, "max_drawdown": -0.24},
                "concentration": {"largest_weight": 0.08, "top5_weight": 0.42, "effective_holdings": 17.2},
                "metadata_exposures": {"sector": {"Technology": 0.31, "Financials": 0.22}},
            },
            "candidate_impact": [{
                "status": "ok", "name": "PRIVATE_CANDIDATE", "verdict": "IMPROVES",
                "correlation_to_portfolio": 0.2, "delta_annualized_volatility": -0.003,
                "delta_var_1d": -0.0004,
            }],
        }),
        encoding="utf-8",
    )
    (risk_dir / "portfolio_alerts_latest.json").write_text(json.dumps({"alerts": []}), encoding="utf-8")
    public_path, private_path = build_mobile_brief(tmp_path)
    public = public_path.read_text(encoding="utf-8")
    assert private_path is not None
    private = private_path.read_text(encoding="utf-8")
    assert "PRIVATE_CANDIDATE" not in public
    assert "0.91" not in public
    assert "あなたのポートフォリオへの影響" in private
    assert "現在の保有は30銘柄" in private
    assert "PRIVATE_CANDIDATE" in private
    assert "分散改善候補" in private
