from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from release_status import SYSTEM_VERSION


def _load_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except Exception:
        return []


def _number(value: Any, default: float | None = None) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _percent(value: Any, digits: int = 1) -> str:
    number = _number(value)
    return "算出不能" if number is None else f"{number * 100:.{digits}f}%"


def _signed(value: Any, digits: int = 1) -> str:
    number = _number(value)
    return "算出不能" if number is None else f"{number:+.{digits}f}"


def _candidate_name(row: dict[str, Any]) -> str:
    return str(row.get("name") or row.get("ticker") or row.get("code") or row.get("symbol") or "名称不明")


def _regime_delta(root: Path, current: dict[str, Any]) -> tuple[dict[str, float], str]:
    history = _load_csv(root / "data/regime/market_regime_history.csv")
    if len(history) < 2:
        return {}, "前回との比較データはまだ十分ではありません。"
    previous = history[-2]
    current_row = history[-1]
    keys = {
        "score": "score",
        "trend": "component_trend",
        "stress": "component_stress",
        "participation": "component_participation",
        "liquidity": "component_liquidity",
        "positioning": "component_positioning",
    }
    delta: dict[str, float] = {}
    for out_key, csv_key in keys.items():
        before = _number(previous.get(csv_key))
        after = _number(current_row.get(csv_key))
        if before is not None and after is not None:
            delta[out_key] = after - before

    current_label = str(current.get("regime_label") or current_row.get("label") or "不明")
    previous_label = str(previous.get("label") or "不明")
    if current_label != previous_label:
        summary = f"市場レジームは前回の{previous_label}から{current_label}へ変わりました。"
    elif delta.get("liquidity", 0) <= -3:
        summary = "地合いの分類は変わっていませんが、流動性が前回より低下しています。"
    elif delta.get("score", 0) >= 2:
        summary = "市場レジームは維持され、総合状態は前回より改善しています。"
    elif delta.get("score", 0) <= -2:
        summary = "市場レジームは維持されていますが、総合状態は前回より悪化しています。"
    else:
        summary = "市場レジームは前回からほぼ横ばいです。"
    return delta, summary


def _daily_theme_counts(root: Path) -> dict[str, Counter[str]]:
    path = root / "data/daily_report.md"
    if not path.exists():
        return {}
    counts: dict[str, Counter[str]] = {}
    in_table = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.strip() == "## Theme distribution in unfiltered score leaders":
            in_table = True
            continue
        if in_table and line.startswith("## "):
            break
        if not in_table or not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 3 or cells[0] in {"Market", "---"}:
            continue
        try:
            counts.setdefault(cells[0], Counter())[cells[1]] = int(cells[2])
        except ValueError:
            continue
    return counts


def _theme_summary(root: Path, rows: list[dict[str, str]]) -> tuple[dict[str, Counter[str]], str]:
    daily_counts = _daily_theme_counts(root)
    counts: dict[str, Counter[str]] = {}
    fragments: list[str] = []
    for market, label in (("JP", "日本"), ("US", "米国")):
        if market in daily_counts:
            counter = daily_counts[market]
        else:
            subset = [r for r in rows if str(r.get("market")) == market]
            subset.sort(key=lambda r: _number(r.get("market_rank"), 1e9) or 1e9)
            counter = Counter(str(r.get("theme") or "Other") for r in subset[:20])
        counts[market] = counter
        top = [(theme, n) for theme, n in counter.most_common(2) if theme != "Other"]
        if top:
            fragments.append(f"{label}は" + "、".join(f"{theme}が{n}銘柄" for theme, n in top))
    if not fragments:
        return counts, "上位銘柄に明確なテーマ集中は検出されていません。"
    return counts, "。".join(fragments) + "で、上位銘柄に偏りがあります。"


def _rank_change_story(rows: list[dict[str, str]]) -> str:
    movers: list[tuple[float, dict[str, str]]] = []
    for row in rows:
        value = _number(row.get("rank_change"))
        if value is not None and value >= 15:
            movers.append((value, row))
        elif str(row.get("daily_change") or "").lower() in {"rank_up", "new", "surged"}:
            movers.append((value or 0.0, row))
    movers.sort(key=lambda item: item[0], reverse=True)
    if not movers:
        return "上位候補に大きな順位上昇はなく、新しい強いトレンドが出たというより、既存の選好が続いています。"
    names = "、".join(_candidate_name(row) for _, row in movers[:3])
    return f"{names}の順位上昇が目立ちます。材料と現在価格を確認する優先候補です。"


def _public_story(root: Path) -> tuple[list[str], dict[str, Any]]:
    ctx = _load_json(root / "data/decision_context_latest.json")
    quality_file = _load_json(root / "data/quality_report.json")
    regime = _load_json(root / "data/regime/market_regime_latest.json")
    supply = _load_json(root / "data/supply_demand/supply_demand_summary_latest.json")
    alerts = _load_json(root / "data/alerts/alerts_latest.json")
    rows = _load_csv(root / "data/screening_latest.csv")
    quality = ctx.get("quality") or {}
    policy = ctx.get("policy_guardrails") or {}
    components = regime.get("components") or {}
    evidence = regime.get("evidence") or {}
    execution_overlay = regime.get("execution_overlay") or {}
    sq = execution_overlay.get("sq") or _load_json(root / "data/regime/sq_execution_overlay_latest.json")
    delta, delta_story = _regime_delta(root, regime)
    theme_counts, theme_story = _theme_summary(root, rows)
    rank_story = _rank_change_story(rows)

    score = _number(regime.get("regime_score"))
    vix = _number(evidence.get("vix"))
    treasury_vol = _number(evidence.get("treasury_volatility_proxy"))
    treasury_vol_percentile = _number(evidence.get("treasury_volatility_percentile_rank"))
    liquidity = _number(components.get("liquidity"))
    gate = str(policy.get("decision_gate") or "UNKNOWN")
    quality_actionable = bool(quality.get("actionable"))
    regime_actionable = bool(regime.get("actionable"))
    highest = str(alerts.get("highest_severity") or "INFO")
    concentrated = any(sum(n for theme, n in counter.items() if theme != "Other") >= 7 for counter in theme_counts.values())

    sq_active = bool(sq.get("active"))
    sq_days = _number(sq.get("days_to_sq"))
    sq_caution = _number(sq.get("execution_caution_points"), 0.0) or 0.0
    sq_cap = _number(sq.get("caution_cap_points"), 15.0) or 15.0
    sq_confidence = _number(sq.get("confidence"))
    sq_status = str(sq.get("data_status") or "missing")
    sq_date = str(sq.get("next_major_sq_date") or "不明")

    if not quality_actionable or gate.startswith("BLOCK"):
        headline = "データに欠損があります。確認済みの根拠で分析を継続します。"
        action = "保有・追加・縮小・売却・現金を比較し、不足する根拠と執行前に確認すべき事項を明示します。"
    elif highest in {"CRITICAL", "WARNING"}:
        headline = "警告の内容と既存ポジション・新規候補のリスクを比較する日です。"
        action = "警告対象との重複と個別の根拠を確認し、売買は独立した選択肢として評価します。"
    elif not regime_actionable:
        headline = "分析は継続できますが、市場レジームの重要データが不足しています。"
        action = "候補の調査を継続し、信用・金融環境の未確認部分は該当する結論の確度に反映します。"
    elif (liquidity is not None and liquidity < 40) or concentrated:
        headline = "相場は落ち着いていますが、今日は買い急がず候補を絞る日です。"
        action = "保有テーマとの相関・流動性と代替候補を比較します。"
    else:
        headline = "地合いと個別リスクを踏まえて候補を比較します。"
        action = "最新決算・現在価格・資金需要・期待収益を確認し、保有と新規候補を同じ基準で評価します。"

    if sq_active and sq_caution >= 6 and quality_actionable and regime_actionable and highest not in {"CRITICAL", "WARNING"}:
        action += " メジャーSQの短期需給は銘柄評価ではなく執行だけに反映し、成行を避け、分割・深めの指値を優先します。"
    elif sq_active and sq_caution >= 3 and quality_actionable and regime_actionable and highest not in {"CRITICAL", "WARNING"}:
        action += " SQ週のため、買う場合は成行で追わず指値を優先します。"

    if vix is not None and vix < 20 and liquidity is not None and liquidity < 40:
        interpretation = "VIXは落ち着いている一方、売買の厚みは弱めです。指数が穏やかでも、個別株では値が飛びやすい状態です。"
    elif vix is not None and vix >= 30:
        interpretation = "市場の恐怖感が高く、通常より値動きが荒い状態です。"
    else:
        interpretation = "市場のストレスと参加の広がりを見ながら、個別銘柄を選別する局面です。"

    if treasury_vol_percentile is not None and treasury_vol_percentile >= 0.90:
        treasury_story = f"米国債金利の実現ボラは年率{treasury_vol:.1f}bp、過去観測の上位{(1-treasury_vol_percentile)*100:.0f}%です。ICE MOVEではありませんが、金利ショックへの警戒が必要です。" if treasury_vol is not None else "米国債金利の実現ボラが過去観測の90パーセンタイル以上です。ICE MOVEではありませんが、金利ショックへの警戒が必要です。"
    elif treasury_vol_percentile is not None:
        treasury_story = f"米国債金利の実現ボラproxyは{treasury_vol_percentile*100:.0f}パーセンタイルで、ICE MOVEとは別の公式米財務省データによる参考値です。"
    else:
        treasury_story = "米国債金利ボラproxyは未取得です。欠損を推定で補完しません。"

    if sq_active:
        days_text = f"{int(sq_days)}日" if sq_days is not None else "数日"
        confidence_text = f"確信度{sq_confidence:.0%}" if sq_confidence is not None else "確信度不明"
        if sq_caution >= 10:
            sq_story = f"メジャーSQ（{sq_date}）まで{days_text}。執行警戒度は{sq_caution:.1f}/{sq_cap:.0f}で高めです。銘柄評価は変えず、注文だけを分割し、成行で追わない運用を優先します。"
        elif sq_caution >= 6:
            sq_story = f"メジャーSQ（{sq_date}）まで{days_text}。執行警戒度は{sq_caution:.1f}/{sq_cap:.0f}で中程度です。買い候補があっても、SQ通過前後の価格形成を意識して分割・指値を優先します。"
        elif sq_caution >= 3:
            sq_story = f"メジャーSQ（{sq_date}）まで{days_text}。執行警戒度は{sq_caution:.1f}/{sq_cap:.0f}で軽度です。戦略を変えるほどではありませんが、成行で価格を追う必要はありません。"
        else:
            sq_story = f"メジャーSQ（{sq_date}）まで{days_text}ですが、現時点の執行警戒度は{sq_caution:.1f}/{sq_cap:.0f}です。SQだけを理由に売買方針を変える水準ではありません。"
        if sq_status != "ok":
            sq_story += f" 建玉・ロール等の詳細データは{sq_status}（{confidence_text}）なので、上か下かの方向は推定しません。"
        else:
            sq_story += f" 詳細データは取得済み（{confidence_text}）ですが、建玉だけから上か下かを決め打ちしません。"
    else:
        sq_story = "現在はメジャーSQの執行警戒期間外です。SQ要因による注文条件の変更はありません。"

    supply_status = str(supply.get("data_status") or "missing")
    supply_coverage = supply.get("coverage") or {}
    supply_notable = supply.get("notable_contexts") or []
    if supply_status == "missing":
        supply_story = "監視銘柄の浮動株・空売り需給は未取得です。欠損を前回値や推定値で補いません。"
    else:
        supply_story = (
            f"監視対象の浮動株比率カバレッジは{_percent(supply_coverage.get('free_float_ratio'))}、"
            f"空売り需給は{_percent(supply_coverage.get('short_interest'))}、"
            f"当日出来高比較は{_percent(supply_coverage.get('current_vs_average_volume'))}です。"
        )
    if supply_notable:
        labels = "、".join(
            f"{item.get('name') or item.get('ticker') or item.get('code')}（{item.get('context_flags')}）"
            for item in supply_notable[:4]
        )
        supply_story += f" 例外観測は{labels}です。"
    supply_story += " これは方向予測ではなく、値動きの増幅と執行難易度を確認する補助情報です。"

    alerts_lines: list[str] = []
    for alert in (alerts.get("alerts") or [])[:4]:
        alerts_lines.append(f"- **{alert.get('severity', 'INFO')}** {alert.get('title', '詳細不明')} — 売買指示ではなく確認対象です。")
    if not alerts_lines:
        alerts_lines.append("- 売買判断を変える例外は検出されていません。")

    leaders: list[str] = []
    for market, label in (("JP", "日本"), ("US", "米国")):
        subset = [r for r in rows if str(r.get("market")) == market and str(r.get("research_status", "research_candidate")) == "research_candidate"]
        subset.sort(key=lambda r: _number(r.get("market_rank"), 1e9) or 1e9)
        names = "、".join(_candidate_name(r) for r in subset[:4]) or "候補なし"
        leaders.append(f"- {label}：{names}")

    scored = quality_file.get("scored_count", "不明")
    universe = quality_file.get("universe_count", "不明")
    missing_rate = _number(quality_file.get("price_missing_rate"))
    quality_score = _number(quality.get("quality_score"))
    generated = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines = [
        f"# 朝の投資ブリーフ {SYSTEM_VERSION}",
        "",
        "## 3分で読む結論",
        "",
        f"**{headline}**",
        "",
        f"市場レジームは**{regime.get('regime_label', '不明')}**、総合スコアは{score:.1f}です。" if score is not None else f"市場レジームは**{regime.get('regime_label', '不明')}**です。",
        f"{delta_story}{interpretation}",
        "",
        "## 前回から何が変わった？",
        "",
        f"- 総合スコア：{_signed(delta.get('score'))}ポイント",
        f"- トレンド：{_signed(delta.get('trend'))}ポイント",
        f"- 市場参加の広がり：{_signed(delta.get('participation'))}ポイント",
        f"- 流動性：{_signed(delta.get('liquidity'))}ポイント",
        f"- {rank_story}",
        "",
        "## 今の相場を人間の言葉で",
        "",
        f"{theme_story}{interpretation}",
        treasury_story,
        "同じテーマの上位銘柄を複数買うと、銘柄数が増えても実質的な分散にならない点に注意してください。",
        "",
        "## SQ・短期需給",
        "",
        sq_story,
        "SQは短期需給の補助レイヤーです。銘柄ランキング、ファンダメンタルズ評価、投資仮説は変更しません。",
        "",
        "## 個別銘柄の需給",
        "",
        supply_story,
        "浮動株・出来高・空売りの観測は、銘柄ランキング、ファンダメンタルズ評価、投資仮説を変更しません。",
        "",
        "## 今日の注意点",
        "",
        *alerts_lines,
        "",
        "## 調査の入口",
        "",
        *leaders,
        "",
        "上記は買いリストではありません。現在価格、最新決算、開示、保有資産との重複を確認するための調査対象です。",
        "",
        "## 今日の戦略",
        "",
        f"**{action}**",
        "買う場合も、候補1銘柄をポートフォリオの2%で試算し、β・VaR・集中度が改善するものを優先します。",
        "",
        "## あなたのポートフォリオ",
        "",
        "保有情報を含む分析は、同一実行内の非公開版で生成します。公開版には銘柄名・比率・個人リスク値を保存しません。",
        "",
        "## 判断の確からしさ",
        "",
        f"データ品質は{_percent(quality_score)}。{universe}銘柄中{scored}銘柄を採点し、価格欠損率は{_percent(missing_rate)}です。",
        "公式財務データが不足する場合は、証券会社画面と企業の公式開示を確認するまで注文しません。",
        "",
        f"生成時刻（UTC）：{generated}",
    ]
    context = {
        "headline": headline,
        "action": action,
        "gate": gate,
        "quality_actionable": quality_actionable,
        "regime_actionable": regime_actionable,
        "highest": highest,
    }
    return lines, context


def _private_story(root: Path, public_lines: list[str], context: dict[str, Any]) -> list[str] | None:
    risk = _load_json(root / ".private/portfolio_risk/portfolio_risk_latest.json")
    if not risk:
        return None
    private_alerts = _load_json(root / ".private/portfolio_risk/portfolio_alerts_latest.json")
    portfolio = risk.get("portfolio") or {}
    metrics = portfolio.get("metrics") or {}
    concentration = portfolio.get("concentration") or {}
    exposures = portfolio.get("metadata_exposures") or {}
    holdings = portfolio.get("holdings", "不明")

    top5 = _number(concentration.get("top5_weight"))
    largest = _number(concentration.get("largest_weight"))
    effective = _number(concentration.get("effective_holdings"))
    if top5 is not None and top5 >= 0.5:
        concentration_story = "上位5銘柄への集中が高く、次の追加投資は分散改善を最優先にします。"
    elif effective is not None and effective < 10:
        concentration_story = "保有銘柄数に比べて実質分散が弱く、値動きは一部銘柄に左右されやすい状態です。"
    else:
        concentration_story = "集中度は直ちに防御行動を必要とする水準ではありません。"

    exposure_lines: list[str] = []
    for key, label in (("sector", "業種"), ("currency", "通貨"), ("region", "地域"), ("style", "スタイル")):
        values = exposures.get(key) or {}
        if isinstance(values, dict) and values:
            top = sorted(values.items(), key=lambda item: _number(item[1], 0.0) or 0.0, reverse=True)[:3]
            exposure_lines.append(f"- {label}：" + "、".join(f"{name} {_percent(weight)}" for name, weight in top))
    if not exposure_lines:
        exposure_lines.append("- 業種・通貨などの属性データは不足しているため、推測しません。")

    impacts = [x for x in (risk.get("candidate_impact") or []) if x.get("status") == "ok"]
    improves = [x for x in impacts if x.get("verdict") == "IMPROVES"]
    worsens = [x for x in impacts if x.get("verdict") == "WORSENS"]
    neutral = [x for x in impacts if x.get("verdict") == "NEUTRAL"]

    candidate_lines: list[str] = []
    for title, items in (("分散改善候補", improves), ("中立", neutral), ("リスク悪化候補", worsens)):
        if not items:
            continue
        candidate_lines.append(f"### {title}")
        for item in items[:5]:
            candidate_lines.append(
                f"- {_candidate_name(item)}：相関{_number(item.get('correlation_to_portfolio')) or 0:.2f}、"
                f"年率ボラ変化{_percent(item.get('delta_annualized_volatility'), 2)}、"
                f"1日VaR変化{_percent(item.get('delta_var_1d'), 2)}"
            )
    if not candidate_lines:
        candidate_lines.append("- 候補追加効果を判定できるだけの市場データがありません。")

    alert_items = private_alerts.get("alerts") or []
    private_alert_lines = [f"- **{a.get('severity', 'INFO')}** {a.get('title', a.get('code', '詳細不明'))}：{a.get('message', '')}" for a in alert_items]
    if not private_alert_lines:
        private_alert_lines.append("- ポートフォリオ固有の例外は検出されていません。")

    private = list(public_lines)
    private += [
        "",
        "# 非公開：あなたのポートフォリオへの影響",
        "",
        f"現在の保有は{holdings}銘柄です。{concentration_story}",
        "",
        "## まず確認するリスク",
        "",
        f"- 市場β：{_number(metrics.get('beta')) if _number(metrics.get('beta')) is not None else '算出不能'}",
        f"- 年率ボラティリティ：{_percent(metrics.get('annualized_volatility'))}",
        f"- 1日VaR（通常の悪い日）：{_percent(metrics.get('var_1d'))}",
        f"- 1日CVaR（さらに悪い日の平均）：{_percent(metrics.get('cvar_1d'))}",
        f"- 過去最大ドローダウン：{_percent(metrics.get('max_drawdown'))}",
        f"- 最大銘柄比率：{_percent(largest)}／上位5銘柄比率：{_percent(top5)}",
        f"- 実質保有銘柄数：{effective:.1f}" if effective is not None else "- 実質保有銘柄数：算出不能",
        "",
        "## 偏り",
        "",
        *exposure_lines,
        "",
        "## 候補を2%加えた場合",
        "",
        *candidate_lines,
        "",
        "候補評価は分散効果だけの判定です。事業価値・決算・現在価格を確認するまでは買い判断にしません。",
        "",
        "## ポートフォリオ固有の注意",
        "",
        *private_alert_lines,
        "",
        "## あなた向けの今日の行動",
        "",
        f"**{context['action']}**",
        "分散改善候補があっても、既存の同一テーマ保有を確認し、必要なら入れ替えで対応します。銘柄数を増やすこと自体は目的にしません。",
        "",
        "PRIVATE：このファイルは公開リポジトリや公開Actions artifactへ保存しません。",
    ]
    return private


def build_mobile_brief(root: str | Path = ".") -> tuple[Path, Path | None]:
    root = Path(root)
    public_lines, context = _public_story(root)
    public_path = root / "data/mobile_brief_latest.md"
    public_path.parent.mkdir(parents=True, exist_ok=True)
    public_path.write_text("\n".join(public_lines) + "\n", encoding="utf-8")

    private_lines = _private_story(root, public_lines, context)
    private_path: Path | None = None
    if private_lines is not None:
        private_path = root / ".private/mobile_brief_private_latest.md"
        private_path.parent.mkdir(parents=True, exist_ok=True)
        private_path.write_text("\n".join(private_lines) + "\n", encoding="utf-8")
    return public_path, private_path
