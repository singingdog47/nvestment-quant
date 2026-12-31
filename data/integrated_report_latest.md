# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-31T15:21:34+00:00

## 1. 結論 / 今日の優先アクション
- **WAIT / DATA QUALITY REVIEW**
- Decision gate: `BLOCK_DATA_QUALITY`
- Screening / intelligence data actionable: `False`
- Regime context actionable: `True`
- Overall analysis mode: `BLOCKED`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 50.71
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 17.510000228881836
- Treasury realized-vol proxy (not ICE MOVE): 61.237 bps annualized; percentile=0.1905
- Flags: THIN_LIQUIDITY

## 3. 個別銘柄の需給コンテキスト
- Data status: ok
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=100.0%, short-interest=21.5%, current/average volume=100.0%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [JP] ワークマン: TIGHT_FLOAT|HIGH_FLOAT_TURNOVER|TIGHT_FLOAT_HIGH_TURNOVER
- [JP] pluszero,Inc.: HIGH_FLOAT_TURNOVER|VOLUME_EXPANSION|PRICE_DOWN_ON_VOLUME_EXPANSION
- [US] LTC Properties, Inc. Common Stock: SHORT_CROWDING|SHORT_INTEREST_RISING
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING|SHORT_INTEREST_RISING
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Mechanics Bancorp - Class A Common Stock: TIGHT_FLOAT|SHORT_CROWDING
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=2, Brier=0.2525（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 17, 'WARNING': 4, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス
- [WARNING] DATA_QUALITY / Data quality blocks investment conclusions
- [WARNING] LIQUIDITY / Market liquidity is weak
- [WARNING] LIQUIDITY / Thin liquidity flag active
- [WATCH] COMPANY_EVENT / 【特別広告：冬のおともににじさんじ】出会えたらラッキー！東京・大阪のタクシー車窓＆渋谷マークシティ ランタンディスプレイに「にじたうん 1ちょうめ」が2026年12月27日(日)より順次登場！ - ANYCOLOR株式会社
- [WATCH] COMPANY_EVENT / 目標は東京ドーム！ ANYCOLOR新プロジェクト「SHICS」発「SKI:PHIX」が拓く音楽特化の景色【デビュー配信レポート】 - QJWeb クイック・ジャパン ウェブ
- [WATCH] COMPANY_EVENT / 【勝ち組？】FOOD & LIFE COMPANIES（あきんどスシロー）の就職偏差値･難易度と平均年収の企業研究【激務？やばい？】 - 就職偏差値.com
- [WATCH] COMPANY_EVENT / 100人の物語を100本のCMに。日本中のあなたに確かな力を、KDDIの新たな決意 - Spark Journal by KDDI

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=78.34883168555062 | cross_pct=100.0
- 2. Mito Securities Co.,Ltd. 8622.T | market_rank=2.0 | raw=74.1076987406024 | cross_pct=99.94850669412976
- 3. Strike Group Co.,Ltd. 6196.T | market_rank=3.0 | raw=74.09093447320507 | cross_pct=99.89701338825952
- 4. ELECOM CO.,LTD. 6750.T | market_rank=4.0 | raw=73.72904893181526 | cross_pct=99.8455200823893
- 5. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=5.0 | raw=73.53238320157121 | cross_pct=99.79402677651905

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=84.4406025702605 | cross_pct=100.0
- 2. Scorpio Tankers Inc. Common Shares STNG | market_rank=2.0 | raw=83.39666813045228 | cross_pct=99.96918335901387
- 3. DHT Holdings, Inc. DHT | market_rank=3.0 | raw=82.73281368524593 | cross_pct=99.93836671802774
- 4. Carter Bankshares, Inc. - Common Stock CARE | market_rank=4.0 | raw=81.91168725710386 | cross_pct=99.9075500770416
- 5. National Health Investors, Inc. Common Stock NHI | market_rank=7.0 | raw=80.9852920852256 | cross_pct=99.8151001540832

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=84.4406025702605
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=78.34883168555062
- 3. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.96918335901387 | raw=83.39666813045228
- 4. [JP] Mito Securities Co.,Ltd. | cross_pct=99.94850669412976 | raw=74.1076987406024
- 5. [US] DHT Holdings, Inc. | cross_pct=99.93836671802774 | raw=82.73281368524593
- 6. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.9075500770416 | raw=81.91168725710386
- 7. [JP] Strike Group Co.,Ltd. | cross_pct=99.89701338825952 | raw=74.09093447320507
- 8. [JP] ELECOM CO.,LTD. | cross_pct=99.8455200823893 | raw=73.72904893181526
- 9. [US] National Health Investors, Inc. Common Stock | cross_pct=99.8151001540832 | raw=80.9852920852256
- 10. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.79402677651905 | raw=73.53238320157121
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1755
- Eligible for model-change review: True
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|3m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [INFO] rank_bucket / top10|3m: Benchmark-relative performance is historically positive; retain for monitoring, not automatic promotion.
- [WATCH] rank_bucket / top3|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.

## 7. データ品質 / 反証
- Quality score: 0.675
- Primary source health (configured feeds only): 0.667
- Primary fundamental coverage: 0.215
- Secondary fundamental coverage: 1.0
- Effective fundamental coverage: 0.865
- Fundamental evidence tier: mixed
- Optional primary feeds not configured (confidence booster; not a hard decision blocker):
  - TDnet: Authorised TDnet feed not configured; disclosure coverage unverified
- Missing data must not be converted into unsupported buy/sell conclusions.

## 8. ポートフォリオ
- 公開版には保有情報・私有リスク値を保存しません。
- 同一実行内で private engine が成功した場合、リスク・バリュエーション・月次寄与度を私有版に統合します。
- 残高増減はTWRとして扱わず、入出金境界データが不足する場合は運用成績を withheld にします。

<!-- PAYPAY_SWING_START -->
## PayPay Swing

- 監視判定: **WAIT_RESEARCH** — 首位スタンダードは46.3点だが確認閾値未達
- 上位: スタンダード 46.3 / テクノロジー 43.4 / 金（ゴールド） 33.8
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
