# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-18T13:58:23+00:00

## 1. 結論 / 今日の優先アクション
- **RISK REVIEW BEFORE NEW ACTION**
- Decision gate: `OPEN_FOR_ANALYSIS`
- Screening / intelligence data actionable: `True`
- Regime context actionable: `True`
- Overall analysis mode: `OPEN_FOR_ANALYSIS`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 46.81
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 20.709999084472656
- Treasury realized-vol proxy (not ICE MOVE): 94.247 bps annualized; percentile=0.8929
- Flags: none

## 3. 個別銘柄の需給コンテキスト
- Data status: partial
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=75.5%, short-interest=28.3%, current/average volume=75.5%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING|VOLUME_EXPANSION|PRICE_DOWN_ON_VOLUME_EXPANSION
- [US] Ironwood Pharmaceuticals, Inc. - Class A Common Stock: HIGH_FLOAT_TURNOVER|SHORT_CROWDING|VOLUME_EXPANSION|PRICE_UP_ON_VOLUME_EXPANSION|POTENTIAL_SHORT_SQUEEZE_CONTEXT
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Radian Group Inc. Common Stock: SHORT_CROWDING
- [JP] コーエーテクモホールディングス: TIGHT_FLOAT
- [JP] KDDI: VOLUME_EXPANSION

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=1, Brier=0.20249999999999996（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 25, 'WARNING': 14, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / ＮＥＣ[6701]：自己株式の公開買付けの結果及び自己株式の取得終了に関するお知らせ 2026年12月15日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / 三越伊勢丹ホールディングス[3099]：自己株式の取得状況（途中経過）に関するお知らせ 2026年12月1日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / 水戸証券[8622]：自己株式取得に係る事項の決定に関するお知らせ 2026年10月29日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / 浜松ホトニクス[6965]：譲渡制限付株式報酬としての自己株式の処分に関するお知らせ 2026年12月18日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス
- [WARNING] COMPANY_EVENT / SEC 10-Q filing
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / SEC 6-K filing

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=79.28238998753906 | cross_pct=100.0
- 2. MIZUHO MEDY CO.,LTD. 4595.T | market_rank=2.0 | raw=74.78665855146761 | cross_pct=99.94866529774127
- 3. Strike Group Co.,Ltd. 6196.T | market_rank=3.0 | raw=74.4863630228811 | cross_pct=99.89733059548254
- 4. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=4.0 | raw=73.98875164365519 | cross_pct=99.84599589322382
- 5. ELECOM CO.,LTD. 6750.T | market_rank=5.0 | raw=73.9661085699263 | cross_pct=99.7946611909651

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=84.08736005780814 | cross_pct=100.0
- 2. Carter Bankshares, Inc. - Common Stock CARE | market_rank=2.0 | raw=82.55518660453214 | cross_pct=99.96940024479805
- 3. Scorpio Tankers Inc. Common Shares STNG | market_rank=3.0 | raw=81.3539427666227 | cross_pct=99.93880048959608
- 4. DHT Holdings, Inc. DHT | market_rank=4.0 | raw=81.30352584445646 | cross_pct=99.90820073439413
- 5. National Health Investors, Inc. Common Stock NHI | market_rank=5.0 | raw=80.57123752963898 | cross_pct=99.87760097919217

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=84.08736005780814
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=79.28238998753906
- 3. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.96940024479805 | raw=82.55518660453214
- 4. [JP] MIZUHO MEDY CO.,LTD. | cross_pct=99.94866529774127 | raw=74.78665855146761
- 5. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.93880048959608 | raw=81.3539427666227
- 6. [US] DHT Holdings, Inc. | cross_pct=99.90820073439413 | raw=81.30352584445646
- 7. [JP] Strike Group Co.,Ltd. | cross_pct=99.89733059548254 | raw=74.4863630228811
- 8. [US] National Health Investors, Inc. Common Stock | cross_pct=99.87760097919217 | raw=80.57123752963898
- 9. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.84599589322382 | raw=73.98875164365519
- 10. [JP] ELECOM CO.,LTD. | cross_pct=99.7946611909651 | raw=73.9661085699263
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1521
- Eligible for model-change review: True
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|3m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [INFO] rank_bucket / top10|3m: Benchmark-relative performance is historically positive; retain for monitoring, not automatic promotion.

## 7. データ品質 / 反証
- Quality score: 0.833
- Primary source health (configured feeds only): 1.0
- Primary fundamental coverage: 0.302
- Secondary fundamental coverage: 0.755
- Effective fundamental coverage: 0.792
- Fundamental evidence tier: mixed
- Missing data must not be converted into unsupported buy/sell conclusions.

## 8. ポートフォリオ
- 公開版には保有情報・私有リスク値を保存しません。
- 同一実行内で private engine が成功した場合、リスク・バリュエーション・月次寄与度を私有版に統合します。
- 残高増減はTWRとして扱わず、入出金境界データが不足する場合は運用成績を withheld にします。

<!-- PAYPAY_SWING_START -->
## PayPay Swing

- 監視判定: **WAIT_RESEARCH** — 首位スタンダードは45.6点だが確認閾値未達
- 上位: スタンダード 45.6 / テクノロジー 41.8 / 金（ゴールド） 39.5
- 数か月スイングのため日次は監視、週次でまとめて再評価。WAITを常に有効な選択肢とします。
- 暗号資産コースはスプレッド負担をコストスコアに反映しています。
<!-- PAYPAY_SWING_END -->

## 9. 開発状況 / 復旧準備
- System version: v2.13
- Development: operational; private Drive history, valuation, monthly attribution v1.1, dynamic cash/tax friction, anti-FOMO execution controls, PayPay swing research monitor, non-directional major-SQ execution timing overlay, and monitored-security supply/demand context active
- Stable fallback branch: `stable-report-v2.6`
- Rollback ready: `True`
- 新版で障害が起きても、固定安定版から公開レポートを生成できる経路を維持します。

## 10. ガードレール
- このレポートは売買指示ではなく、意思決定支援です。
- 自動発注・自動因子ウェイト変更は行いません。
- 『何もしない / 待つ』を常に有効な選択肢として扱います。
