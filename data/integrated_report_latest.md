# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-17T14:26:45+00:00

## 1. 結論 / 今日の優先アクション
- **RISK REVIEW BEFORE NEW ACTION**
- Decision gate: `OPEN_FOR_ANALYSIS`
- Screening / intelligence data actionable: `True`
- Regime context actionable: `True`
- Overall analysis mode: `OPEN_FOR_ANALYSIS`

## 2. 市場レジーム
- Regime: **DEFENSIVE**
- Score: 41.35
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 22.049999237060547
- Treasury realized-vol proxy (not ICE MOVE): 88.136 bps annualized; percentile=0.8214
- Flags: none

## 3. 個別銘柄の需給コンテキスト
- Data status: partial
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=73.6%, short-interest=28.3%, current/average volume=75.5%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING|VOLUME_EXPANSION|PRICE_DOWN_ON_VOLUME_EXPANSION
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING|VOLUME_EXPANSION
- [US] Mechanics Bancorp - Class A Common Stock: TIGHT_FLOAT|SHORT_CROWDING|VOLUME_EXPANSION
- [US] Ironwood Pharmaceuticals, Inc. - Class A Common Stock: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] Radian Group Inc. Common Stock: SHORT_CROWDING
- [JP] コーエーテクモホールディングス: TIGHT_FLOAT

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=1, Brier=0.20249999999999996（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 16, 'WARNING': 9, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス
- [WARNING] COMPANY_EVENT / 5年前「東京海上ホールディングス株」を“130万円分”購入したら「評価額600万円」に！「株価は横ばいでも配当をもらえれば」のはずが、配当も“2.5倍”で「年14万5300円」…なぜ株価4～5倍に？「保険会社の特性」も確認（ファイナンシャルフィールド） - Yahoo!ニュース
- [WARNING] COMPANY_EVENT / SEC 10-Q filing
- [WARNING] COMPANY_EVENT / 有価証券報告書－第20期(2025/10/01－2026/09/30)
- [WARNING] COMPANY_EVENT / 確認書
- [WARNING] COMPANY_EVENT / 内部統制報告書－第20期(2025/10/01－2026/09/30)
- [WARNING] COMPANY_EVENT / 有価証券報告書－第79期(2025/10/01－2026/09/30)
- [WARNING] COMPANY_EVENT / 確認書

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=79.55167464460385 | cross_pct=100.0
- 2. MIZUHO MEDY CO.,LTD. 4595.T | market_rank=2.0 | raw=74.47184446998392 | cross_pct=99.94879672299028
- 3. Strike Group Co.,Ltd. 6196.T | market_rank=3.0 | raw=74.4634167584994 | cross_pct=99.89759344598055
- 4. ELECOM CO.,LTD. 6750.T | market_rank=4.0 | raw=74.05862912448993 | cross_pct=99.84639016897081
- 5. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=5.0 | raw=72.95956271589431 | cross_pct=99.79518689196108

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=84.07883801601871 | cross_pct=100.0
- 2. Carter Bankshares, Inc. - Common Stock CARE | market_rank=2.0 | raw=82.8207648452858 | cross_pct=99.9692118226601
- 3. Scorpio Tankers Inc. Common Shares STNG | market_rank=3.0 | raw=81.59977321468142 | cross_pct=99.9384236453202
- 4. DHT Holdings, Inc. DHT | market_rank=4.0 | raw=81.34237346613325 | cross_pct=99.9076354679803
- 5. National Health Investors, Inc. Common Stock NHI | market_rank=7.0 | raw=80.2653478968648 | cross_pct=99.81527093596058

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=84.07883801601871
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=79.55167464460385
- 3. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.9692118226601 | raw=82.8207648452858
- 4. [JP] MIZUHO MEDY CO.,LTD. | cross_pct=99.94879672299028 | raw=74.47184446998392
- 5. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.9384236453202 | raw=81.59977321468142
- 6. [US] DHT Holdings, Inc. | cross_pct=99.9076354679803 | raw=81.34237346613325
- 7. [JP] Strike Group Co.,Ltd. | cross_pct=99.89759344598055 | raw=74.4634167584994
- 8. [JP] ELECOM CO.,LTD. | cross_pct=99.84639016897081 | raw=74.05862912448993
- 9. [US] National Health Investors, Inc. Common Stock | cross_pct=99.81527093596058 | raw=80.2653478968648
- 10. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.79518689196108 | raw=72.95956271589431
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1511
- Eligible for model-change review: True
- [WATCH] action / REVIEW|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|3m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.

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

- 監視判定: **WAIT_RESEARCH** — 首位スタンダードは36.5点だが確認閾値未達
- 上位: スタンダード 36.5 / テクノロジー 34.2 / 金（ゴールド） 34.1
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
