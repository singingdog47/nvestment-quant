# Investment Quant Daily Integrated Report v2.13

Generated (UTC): 2026-12-24T14:55:11+00:00

## 1. 結論 / 今日の優先アクション
- **WAIT / DATA QUALITY REVIEW**
- Decision gate: `BLOCK_DATA_QUALITY`
- Screening / intelligence data actionable: `False`
- Regime context actionable: `True`
- Overall analysis mode: `BLOCKED`

## 2. 市場レジーム
- Regime: **NEUTRAL**
- Score: 56.32
- Confidence: 1.0
- Data status: ok
- Actionability reasons: none
- VIX: 15.3100004196167
- Treasury realized-vol proxy (not ICE MOVE): 81.718 bps annualized; percentile=0.6706
- Flags: THIN_LIQUIDITY

## 3. 個別銘柄の需給コンテキスト
- Data status: ok
- Scope: public watchlist plus screening leaders; private portfolio excluded
- Coverage: free-float=100.0%, short-interest=21.5%, current/average volume=100.0%
- 用途は監視・執行注意・退出流動性の確認に限定し、銘柄順位・ファンダメンタルズ評価・投資仮説は変更しません。
- [JP] ワークマン: TIGHT_FLOAT|HIGH_FLOAT_TURNOVER|TIGHT_FLOAT_HIGH_TURNOVER
- [JP] Wantedly,Inc: TIGHT_FLOAT|VOLUME_EXPANSION|PRICE_DOWN_ON_VOLUME_EXPANSION
- [US] DHT Holdings, Inc.: HIGH_FLOAT_TURNOVER|SHORT_CROWDING
- [US] Carter Bankshares, Inc. - Common Stock: SHORT_CROWDING
- [US] National Health Investors, Inc. Common Stock: SHORT_CROWDING
- [US] Millrose Properties, Inc. Class A Common Stock: SHORT_CROWDING
- [US] Mechanics Bancorp - Class A Common Stock: TIGHT_FLOAT|SHORT_CROWDING
- [US] Canadian Natural Resources Limited Common Stock: SHORT_CROWDING|SHORT_INTEREST_RISING

## 3a. 短中長期の需給仮説（研究用）
- short / 1-2 weeks: RANGE_OR_UNDECIDED; 仮説=Volume-supported directional continuation is plausible for individually flagged watchlist names; cross-market risk can override.; 反証=A contrary relative return at the predetermined endpoint or worsening rates/credit stress.; 方針=Existing orders unchanged. New purchase only after liquidity, risk and human review.
- medium / 1-3 months: CONDITIONAL_UNDECIDED; 仮説=Sector and positioning rotation may outlast an index bounce; corporate earnings and revised guidance must corroborate.; 反証=Rotation reverses for several weeks or earnings/credit assumptions change materially.; 方針=Review 1-in-1-out replacements, position concentration, and portfolio correlations; no model-driven orders.
- long / 1-3 years: FUNDAMENTALS_NOT_ESTABLISHED; 仮説=Long-run outcomes depend on earnings power, capital allocation, valuation and structural demand, not weekly order flow.; 反証=Thesis deterioration, adverse cash-flow revisions, or lasting competitive disadvantage.; 方針=Core accumulation and strategic holdings require separate cash-flow and thesis checks; no long-term directional forecast without evidence.
- 検証可能な新規需給シグナルなし。欠損を方向予測に変換しません。
- 事後検証: n=2, Brier=0.2525（未校正）

## 4. 例外検知 / アラート
- Highest severity: **WARNING**
- Counts: {'INFO': 0, 'WATCH': 15, 'WARNING': 13, 'CRITICAL': 0}
- [WARNING] COMPANY_EVENT / (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス
- [WARNING] COMPANY_EVENT / 訂正有価証券届出書（参照方式）
- [WARNING] COMPANY_EVENT / SEC 6-K filing
- [WARNING] COMPANY_EVENT / SEC 8-K filing
- [WARNING] COMPANY_EVENT / 訂正発行登録書
- [WARNING] COMPANY_EVENT / 変更報告書
- [WARNING] COMPANY_EVENT / 臨時報告書
- [WARNING] COMPANY_EVENT / 臨時報告書

## 5. スクリーニング上位候補

### 日本株（市場内順位）
- 1. MAEZAWA Holdings CO.,LTD. 575A.T | market_rank=1.0 | raw=79.8583095353653 | cross_pct=100.0
- 2. TRADERS HOLDINGS CO.,LTD. 8704.T | market_rank=2.0 | raw=74.6880796695632 | cross_pct=99.9482669425763
- 3. Strike Group Co.,Ltd. 6196.T | market_rank=3.0 | raw=74.06812781101458 | cross_pct=99.89653388515262
- 4. Ichiyoshi Securities Co.,Ltd. 8624.T | market_rank=4.0 | raw=73.84327142511712 | cross_pct=99.84480082772892
- 5. ELECOM CO.,LTD. 6750.T | market_rank=5.0 | raw=73.83478012446867 | cross_pct=99.79306777030523

### 米国株（市場内順位）
- 1. LTC Properties, Inc. Common Stock LTC | market_rank=1.0 | raw=83.80004448815994 | cross_pct=100.0
- 2. DHT Holdings, Inc. DHT | market_rank=2.0 | raw=82.77839185871981 | cross_pct=99.96936274509804
- 3. Scorpio Tankers Inc. Common Shares STNG | market_rank=3.0 | raw=82.6319533670261 | cross_pct=99.93872549019608
- 4. Carter Bankshares, Inc. - Common Stock CARE | market_rank=5.0 | raw=81.93812514204608 | cross_pct=99.87745098039215
- 5. TORM plc - Class A Common Stock TRMD | market_rank=7.0 | raw=80.86197499909201 | cross_pct=99.81617647058823

### 市場横断リサーチ候補（市場内パーセンタイル比較）
- 1. [US] LTC Properties, Inc. Common Stock | cross_pct=100.0 | raw=83.80004448815994
- 2. [JP] MAEZAWA Holdings CO.,LTD. | cross_pct=100.0 | raw=79.8583095353653
- 3. [US] DHT Holdings, Inc. | cross_pct=99.96936274509804 | raw=82.77839185871981
- 4. [JP] TRADERS HOLDINGS CO.,LTD. | cross_pct=99.9482669425763 | raw=74.6880796695632
- 5. [US] Scorpio Tankers Inc. Common Shares | cross_pct=99.93872549019608 | raw=82.6319533670261
- 6. [JP] Strike Group Co.,Ltd. | cross_pct=99.89653388515262 | raw=74.06812781101458
- 7. [US] Carter Bankshares, Inc. - Common Stock | cross_pct=99.87745098039215 | raw=81.93812514204608
- 8. [JP] Ichiyoshi Securities Co.,Ltd. | cross_pct=99.84480082772892 | raw=73.84327142511712
- 9. [US] TORM plc - Class A Common Stock | cross_pct=99.81617647058823 | raw=80.86197499909201
- 10. [JP] ELECOM CO.,LTD. | cross_pct=99.79306777030523 | raw=73.83478012446867
- 注: cross_pct は各市場内での相対順位。日米の絶対的な割安度・事業品質が同一尺度という意味ではありません。

## 6. 過去判断の検証 / 学習
- Matured observations: 1627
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

- 監視判定: **REVIEW_LEADER** — スタンダードが74.2点、2位との差15.8点。週次レビュー候補
- 上位: スタンダード 74.2 / テクノロジー 58.4 / 金（ゴールド） 34.8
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
