# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-25T14:50:59+00:00

## 1. 結論 / 今日の優先アクション
- **WAIT / DATA QUALITY REVIEW**
- Decision gate: `BLOCK_DATA_QUALITY`
- Screening / intelligence data actionable: `False`
- Regime context actionable: `True`
- Overall analysis mode: `BLOCKED`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 57.22
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 14.819999694824219
- Treasury realized-vol proxy (not ICE MOVE): 79.29 bps annualized; percentile=0.6151
- Flags: THIN_LIQUIDITY

## 3. 個別銘柄の需給コンテキスト
- Data status: ok
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=100.0%, short-interest=21.5%, current/average volume=100.0%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [JP] ワークマン: TIGHT_FLOAT|HIGH_FLOAT_TURNOVER|TIGHT_FLOAT_HIGH_TURNOVER
- [US] LTC Properties, Inc. Common Stock: SHORT_CROWDING|SHORT_INTEREST_RISING
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING|SHORT_INTEREST_RISING
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Mechanics Bancorp - Class A Common Stock: TIGHT_FLOAT|SHORT_CROWDING
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING
- [US] Canadian Natural Resources Limited Common Stock: SHORT_CROWDING|SHORT_INTEREST_RISING

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=2, Brier=0.2525（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 16, 'WARNING': 3, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / 5年前「東京海上ホールディングス株」を“130万円分”購入したら「評価額600万円」に！「株価は横ばいでも配当をもらえれば」のはずが、配当も“2.5倍”で「年14万5300円」…なぜ株価4～5倍に？「保険会社の特性」も確認（ファイナンシャルフィールド） - Yahoo!ニュース
- [WARNING] DATA_QUALITY / Data quality blocks investment conclusions
- [WARNING] LIQUIDITY / Thin liquidity flag active
- [WATCH] COMPANY_EVENT / ChroNoiR ニューシングルのタイトルが「白夜城」に決定！ジャケット写真、収録内容、店舗別オリジナル特典デザインを一挙公開！ | ANYCOLOR株式会社のプレスリリース - PR TIMES
- [WATCH] COMPANY_EVENT / ＡＮＹＣＯＬＯＲ(株)【5032】：決算情報 - Yahoo!ファイナンス
- [WATCH] COMPANY_EVENT / ショップチャンネル、30周年イヤーはいよいよクライマックスへ！ - Excite エキサイト
- [WATCH] COMPANY_EVENT / KDDI、「INFOBAR ZERO」の海外展開を目指すと発表 - CNET Japan
- [WATCH] COMPANY_EVENT / 世界の通信政策分析から変化の兆しを読み解く 経営判断を支えるシンクタンク部門の専門性 - 株式会社KDDI総合研究所

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=80.01267068165974 | cross_pct=100.0
- 2. Mito Securities Co.,Ltd. 8622.T | market_rank=2.0 | raw=74.47263926021016 | cross_pct=99.94821336095288
- 3. Strike Group Co.,Ltd. 6196.T | market_rank=3.0 | raw=74.20193056584998 | cross_pct=99.89642672190575
- 4. MIZUHO MEDY CO.,LTD. 4595.T | market_rank=4.0 | raw=74.1231101081873 | cross_pct=99.84464008285863
- 5. ELECOM CO.,LTD. 6750.T | market_rank=5.0 | raw=73.7623825647851 | cross_pct=99.7928534438115

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=83.95401511518168 | cross_pct=100.0
- 2. DHT Holdings, Inc. DHT | market_rank=2.0 | raw=82.73139098932015 | cross_pct=99.96944699052857
- 3. Scorpio Tankers Inc. Common Shares STNG | market_rank=3.0 | raw=82.5588624544515 | cross_pct=99.93889398105713
- 4. Carter Bankshares, Inc. - Common Stock CARE | market_rank=5.0 | raw=81.9374110178839 | cross_pct=99.87778796211427
- 5. TORM plc - Class A Common Stock TRMD | market_rank=7.0 | raw=80.91210528494159 | cross_pct=99.8166819431714

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=83.95401511518168
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=80.01267068165974
- 3. [US] DHT Holdings, Inc. | cross_pct=99.96944699052857 | raw=82.73139098932015
- 4. [JP] Mito Securities Co.,Ltd. | cross_pct=99.94821336095288 | raw=74.47263926021016
- 5. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.93889398105713 | raw=82.5588624544515
- 6. [JP] Strike Group Co.,Ltd. | cross_pct=99.89642672190575 | raw=74.20193056584998
- 7. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.87778796211427 | raw=81.9374110178839
- 8. [JP] MIZUHO MEDY CO.,LTD. | cross_pct=99.84464008285863 | raw=74.1231101081873
- 9. [US] TORM plc - Class A Common Stock | cross_pct=99.8166819431714 | raw=80.91210528494159
- 10. [JP] ELECOM CO.,LTD. | cross_pct=99.7928534438115 | raw=73.7623825647851
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1643
- Eligible for model-change review: True
- [WATCH] action / REVIEW|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / CONSTRUCTIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] regime / DEFENSIVE|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|1w: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.
- [WATCH] rank_bucket / top1|3m: Benchmark-relative performance is historically weak; review assumptions before increasing its influence.

## 7. データ品質 / 反証
- Quality score: 0.669
- Primary source health (configured feeds only): 0.667
- Primary fundamental coverage: 0.203
- Secondary fundamental coverage: 1.0
- Effective fundamental coverage: 0.853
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

- 監視判定: **REVIEW_LEADER** — スタンダードが74.4点、2位との差16.1点。週次レビュー候補
- 上位: スタンダード 74.4 / テクノロジー 58.2 / ビットコイン 35.7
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
