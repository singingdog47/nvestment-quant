# Exception Alerts v1.9.1

Generated: 2026-12-16T18:00:07+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 7
- WATCH: 18
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_EARNINGS [Mechanics Bancorp - Class A Common Stock]: SEC 10-Q filing
  - New company event detected for Mechanics Bancorp - Class A Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_EARNINGS [Radian Group Inc. Common Stock]: SEC 10-Q filing
  - New company event detected for Radian Group Inc. Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Mechanics Bancorp - Class A Common Stock]: SEC 8-K filing
  - New company event detected for Mechanics Bancorp - Class A Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Radian Group Inc. Common Stock]: SEC 8-K filing
  - New company event detected for Radian Group Inc. Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Radian Group Inc. Common Stock]: SEC 8-K filing
  - New company event detected for Radian Group Inc. Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Radian Group Inc. Common Stock]: SEC 8-K filing
  - New company event detected for Radian Group Inc. Common Stock.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ANYCOLOR株式会社の新プロジェクト「SHICS」が始動 - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ－ＭＳＭＵＦＧが目標株価引き上げ 足元のバリュエーションからの大幅な切り上がりは期待しにくい - TradingView
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: XSOLEILマネージャー座談会 代弁者でありビジネスパートナーとして、チームでユニットに寄り添う - ANYCOLOR MAGAZINE
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: ショップチャンネル 12月18日（金）は「心ときめくご褒美 ジュエリー＆ファッションデイ」を放送 - Infoseek
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDIの5G“普及期”戦略 屋内・低遅延・AI - Impress Watch
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、高速大容量「5G SA」の人口カバー率9割 品質向上へ新機器 - 日本経済新聞
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、通信エリア最適化AIの設計を自動化 設計期間を80％短縮（ケータイ Watch） - Yahoo!ニュース
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC、200体以上のAIエージェント社員を監視する「AIOC」を公開 - ZDNET Japan
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: マーケット速報 - 北國新聞
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 『信長の野望 覇道』公式生放送 - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 『信長の野望･飛翔』タイアップ楽曲紹介PVを公開！「大義名分」など、 ゲームの詳細情報も公開 - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 【～パリ発、チョコレートの祭典～サロン・デュ・ショコラ 2027開催】25回目のアニバーサリーイヤー！ショコラは「贈る文化」から「つながる文化」へ。 | 株式会社 三越伊勢丹ホールディングスのプレスリリース - PR TIMES
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業の保有銘柄一覧 - Yahoo!ファイナンス
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 【アナリスト予想】信越化学工業、27年3月期経常予想。対前週0.2%上昇。(アイフィス株予報) - Yahoo!ファイナンス
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: マーケット速報 - 北國新聞
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス、不思議な強さ - 日経クロステック
  - New company event detected for 浜松ホトニクス.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.
- **WATCH** VOLATILITY/VIX_WATCH: VIX requires monitoring
  - VIX exceeded the watch threshold.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
