# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-21T16:56:24+00:00

## 1. 結論 / 今日の優先アクション
- **RISK REVIEW BEFORE NEW ACTION**
- Decision gate: `OPEN_FOR_ANALYSIS`
- Screening / intelligence data actionable: `True`
- Regime context actionable: `True`
- Overall analysis mode: `OPEN_FOR_ANALYSIS`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 47.54
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 17.579999923706055
- Treasury realized-vol proxy (not ICE MOVE): 93.697 bps annualized; percentile=0.8849
- Flags: THIN_LIQUIDITY

## 3. 個別銘柄の需給コンテキスト
- Data status: partial
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=75.5%, short-interest=32.1%, current/average volume=75.5%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING
- [US] Ironwood Pharmaceuticals, Inc. - Class A Common Stock: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] Canadian Natural Resources Limited Common Stock: SHORT_CROWDING|SHORT_INTEREST_RISING
- [JP] コーエーテクモホールディングス: TIGHT_FLOAT
- [US] Scorpio Tankers Inc. Common Shares: HIGH_FLOAT_TURNOVER|SHORT_INTEREST_RISING

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=1, Brier=0.20249999999999996（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 28, 'WARNING': 17, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / 水戸証券[8622]：自己株式の取得状況および取得終了に関するお知らせ 2026年11月24日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / 有価証券報告書－第12期(2025/10/01－2026/09/30)
- [WARNING] COMPANY_EVENT / 確認書
- [WARNING] COMPANY_EVENT / 内部統制報告書－第12期(2025/10/01－2026/09/30)
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / SEC 6-K filing

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=79.63164103205857 | cross_pct=100.0
- 2. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=2.0 | raw=74.58488468002531 | cross_pct=99.9481865284974
- 3. MIZUHO MEDY CO.,LTD. 4595.T | market_rank=3.0 | raw=74.50587159507555 | cross_pct=99.89637305699482
- 4. Ichiyoshi Securities Co.,Ltd. 8624.T | market_rank=4.0 | raw=74.31399188865548 | cross_pct=99.84455958549223
- 5. Strike Group Co.,Ltd. 6196.T | market_rank=5.0 | raw=74.17838085665969 | cross_pct=99.79274611398964

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=83.97708436137377 | cross_pct=100.0
- 2. Scorpio Tankers Inc. Common Shares STNG | market_rank=2.0 | raw=82.17169646423582 | cross_pct=99.96950289722476
- 3. DHT Holdings, Inc. DHT | market_rank=3.0 | raw=82.02027245029154 | cross_pct=99.93900579444953
- 4. Carter Bankshares, Inc. - Common Stock CARE | market_rank=4.0 | raw=81.96414764307278 | cross_pct=99.90850869167429
- 5. TORM plc - Class A Common Stock TRMD | market_rank=7.0 | raw=80.80614279981958 | cross_pct=99.81701738334858

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=83.97708436137377
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=79.63164103205857
- 3. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.96950289722476 | raw=82.17169646423582
- 4. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.9481865284974 | raw=74.58488468002531
- 5. [US] DHT Holdings, Inc. | cross_pct=99.93900579444953 | raw=82.02027245029154
- 6. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.90850869167429 | raw=81.96414764307278
- 7. [JP] MIZUHO MEDY CO.,LTD. | cross_pct=99.89637305699482 | raw=74.50587159507555
- 8. [JP] Ichiyoshi Securities Co.,Ltd. | cross_pct=99.84455958549223 | raw=74.31399188865548
- 9. [US] TORM plc - Class A Common Stock | cross_pct=99.81701738334858 | raw=80.80614279981958
- 10. [JP] Strike Group Co.,Ltd. | cross_pct=99.79274611398964 | raw=74.17838085665969
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1564
- Eligible for model-change review: True
- [WATCH] action / REVIEW|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.

## 7. データ品質 / 反証
- Quality score: 0.842
- Primary source health (configured feeds only): 1.0
- Primary fundamental coverage: 0.321
- Secondary fundamental coverage: 0.755
- Effective fundamental coverage: 0.811
- Fundamental evidence tier: mixed
- Missing data must not be converted into unsupported buy/sell conclusions.

## 8. ポートフォリオ
- 公開版には保有情報・私有リスク値を保存しません。
- 同一実行内で private engine が成功した場合、リスク・バリュエーション・月次寄与度を私有版に統合します。
- 残高増減はTWRとして扱わず、入出金境界データが不足する場合は運用成績を withheld にします。

<!-- PAYPAY_SWING_START -->
## PayPay Swing

- 監視判定: **WAIT_RESEARCH** — 首位スタンダードは55.6点だが確認閾値未達
- 上位: スタンダード 55.6 / テクノロジー 50.8 / 金（ゴールド） 35.2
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
