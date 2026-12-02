# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-02T04:33:49+00:00

## 1. 結論 / 今日の優先アクション
- **RISK REVIEW BEFORE NEW ACTION**
- Decision gate: `OPEN_FOR_ANALYSIS`
- Screening / intelligence data actionable: `True`
- Regime context actionable: `True`
- Overall analysis mode: `OPEN_FOR_ANALYSIS`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 52.11
- Confidence: 0.938
- Data status: ok
- Actionability reasons: none
- VIX: 19.260000228881836
- Treasury realized-vol proxy (not ICE MOVE): 102.281 bps annualized; percentile=0.9722
- Flags: none

## 3. 個別銘柄の需給コンテキスト
- Data status: partial
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=75.0%, short-interest=28.8%, current/average volume=76.9%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] LTC Properties, Inc. Common Stock: SHORT_CROWDING
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Ironwood Pharmaceuticals, Inc. - Class A Common Stock: SHORT_CROWDING|VOLUME_EXPANSION
- [US] Radian Group Inc. Common Stock: SHORT_CROWDING
- [JP] コーエーテクモホールディングス: TIGHT_FLOAT
- [JP] MIZUHO MEDY CO.,LTD.: VOLUME_EXPANSION

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=1, Brier=0.20249999999999996（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 33, 'WARNING': 7, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / 水戸証券、株主優待を新設して、配当＋優待利回り＝6.4％に！ 3月末に1000株以上の保有で地域特産品がもらえるが、来期以降は｢1年以上の継続保有｣が必須に - ダイヤモンド・オンライン
- [WARNING] COMPANY_EVENT / 水戸証券[8622]：2026年３月期決算短信〔日本基準〕(非連結) 2026年4月28日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
- [WARNING] COMPANY_EVENT / SEC 8-K filing
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / 浜松ホトニクス---ストップ高、1-3月期増益転換で通期予想を上方修正 - 株探
- [WARNING] COMPANY_EVENT / 減益決算でも株価上昇、浜松ホトニクスを買うプロの視点 生成AI需要が生む「未来の上方修正」 - BigGo ファイナンス
- [WARNING] VOLATILITY / Treasury yield volatility is unusually high
- [WATCH] COMPANY_EVENT / ＡＮＹＣＯＬＯＲ(株)【5032】：決算説明会書き起こし - Yahoo!ファイナンス

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=80.09700858343746 | cross_pct=100.0
- 2. MIZUHO MEDY CO.,LTD. 4595.T | market_rank=2.0 | raw=74.53377209025753 | cross_pct=99.95032290114257
- 3. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=3.0 | raw=74.35698566980352 | cross_pct=99.90064580228515
- 4. Strike Group Co.,Ltd. 6196.T | market_rank=4.0 | raw=74.0577853744083 | cross_pct=99.85096870342772
- 5. Mito Securities Co.,Ltd. 8622.T | market_rank=5.0 | raw=74.04207928173878 | cross_pct=99.8012916045703

### 米国株（市場内順位）
- 1. Carter Bankshares, Inc. - Common Stock CARE | market_rank=1.0 | raw=84.63885385784846 | cross_pct=100.0
- 2. LTC Properties, Inc. Common Stock LTC | market_rank=2.0 | raw=82.59543359922255 | cross_pct=99.96931574102486
- 3. Scorpio Tankers Inc. Common Shares STNG | market_rank=3.0 | raw=82.46027884606593 | cross_pct=99.93863148204971
- 4. DHT Holdings, Inc. DHT | market_rank=4.0 | raw=82.04448170623121 | cross_pct=99.90794722307457
- 5. Towne Bank - Common Stock TOWN | market_rank=7.0 | raw=80.63117526362834 | cross_pct=99.81589444614912

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=100.0 | raw=84.63885385784846
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=80.09700858343746
- 3. [US] LTC Properties, Inc. Common Stock | cross_pct=99.96931574102486 | raw=82.59543359922255
- 4. [JP] MIZUHO MEDY CO.,LTD. | cross_pct=99.95032290114257 | raw=74.53377209025753
- 5. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.93863148204971 | raw=82.46027884606593
- 6. [US] DHT Holdings, Inc. | cross_pct=99.90794722307457 | raw=82.04448170623121
- 7. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.90064580228515 | raw=74.35698566980352
- 8. [JP] Strike Group Co.,Ltd. | cross_pct=99.85096870342772 | raw=74.0577853744083
- 9. [US] Towne Bank - Common Stock | cross_pct=99.81589444614912 | raw=80.63117526362834
- 10. [JP] Mito Securities Co.,Ltd. | cross_pct=99.8012916045703 | raw=74.04207928173878
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1314
- Eligible for model-change review: True
- [WATCH] action / REVIEW|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] action / REVIEW|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / NEUTRAL|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.

## 7. データ品質 / 反証
- Quality score: 0.83
- Primary source health (configured feeds only): 1.0
- Primary fundamental coverage: 0.288
- Secondary fundamental coverage: 0.769
- Effective fundamental coverage: 0.788
- Fundamental evidence tier: mixed
- Missing data must not be converted into unsupported buy/sell conclusions.

## 8. ポートフォリオ
- 公開版には保有情報・私有リスク値を保存しません。
- 同一実行内で private engine が成功した場合、リスク・バリュエーション・月次寄与度を私有版に統合します。
- 残高増減はTWRとして扱わず、入出金境界データが不足する場合は運用成績を withheld にします。

<!-- PAYPAY_SWING_START -->
## PayPay Swing

- 監視判定: **WAIT_RESEARCH** — 首位スタンダードは59.0点だが確認閾値未達
- 上位: スタンダード 59.0 / テクノロジー 44.1 / 金（ゴールド） 28.5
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
