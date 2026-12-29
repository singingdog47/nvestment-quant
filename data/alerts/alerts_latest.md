# Exception Alerts v1.9.1

Generated: 2026-12-29T15:50:06+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 5
- WATCH: 14
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_BUYBACK [東京海上ホールディングス]: 東京海上ホールディングス、上限2800億円の自社株買い開始当初に275億円投じる - Tokyo Brief
  - New company event detected for 東京海上ホールディングス.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Canadian Natural Resources Limited Common Stock]: SEC 6-K filing
  - New company event detected for Canadian Natural Resources Limited Common Stock.
- **WARNING** COMPANY_EVENT/EVENT_REGULATORY [NEC]: 【行政DXホワイトペーパー】2040年に向けたデジタル共創ガバメント - NEC
  - New company event detected for NEC.
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「開運!?Oriens福袋 2027」グッズが登場！2027年1月1日(金・祝)12時より販売開始！ - ANYCOLOR株式会社
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「MAIMOTO＆RIKIICHI -Imaginary Day Off-」グッズが登場！2027年1月1日(金・祝)12時より販売開始！ - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ(株)【5032】：決算情報 - Yahoo!ファイナンス
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: (株)ＦＯＯＤ ＆ ＬＩＦＥ ＣＯＭＰＡＮＩＥＳ【3563】：株つぶやき - Yahoo!ファイナンス
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: FOOD＆LIFE（3563）FY2027 月次情報（11月期） - 四季報オンライン
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: コミックマーケット109出展！(12/29～31:東京国際展示場) - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: マーケット速報 - 山陽新聞
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 創立９０周年記念特集 第３部 信越化学工業、ＱＳＴ基板 - 化学工業日報 電子版
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: マーケット速報 - 山陽新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 「特集・謎多き浜ホト」「データセンター800V」 注目5本 - 日経テックフォーサイト - 日本経済新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: CTO「無理」を4人で打破 浜松ホトニクス、目線10年先へ - 日経テックフォーサイト - 日本経済新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス主役へ 「光でなければ成り立たない」 - 日経テックフォーサイト - 日本経済新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 丸野社長「浜松ホトニクスらしさ」の取捨選択 業績悪化を機に - 日経テックフォーサイト - 日本経済新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
