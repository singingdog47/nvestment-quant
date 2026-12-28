# Exception Alerts v1.9.1

Generated: 2026-12-28T02:12:13+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 2
- WATCH: 21
- INFO: 0

## Alerts
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ(株)【5032】：今の株価の理由は？値動きの背景をAIが解説 - Yahoo!ファイナンス
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「にじいろクローゼット もこもこスタイル」グッズが登場！2027年1月1日(金・祝)12時より販売開始！ - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「開運!?Oriens福袋 2027」グッズが登場！2027年1月1日(金・祝)12時より販売開始！ - ANYCOLOR株式会社
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: (株)ＦＯＯＤ ＆ ＬＩＦＥ ＣＯＭＰＡＮＩＥＳ【3563】：株主優待 - Yahoo!ファイナンス
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: FOOD & LIFE COMPANIES（3563）の業績・財務｜LIMO＆ファイナンス｜専門家と実務家が発信する金融経済ニュースサイト - LIMO | くらしとお金の経済メディア
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: ＫＤＤＩ(株)【9433】：株主優待 - Yahoo!ファイナンス
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: au/KDDI、スーパーGTとスーパーフォーミュラサポートチームファン感謝祭 坪井翔/山下健太選手や小林可夢偉/小林利徠斗選手らと交流 - Car Watch
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 約200体のAI社員を人が統治する「AI-Workforce Intelligence Operations Center」の運用を開始 - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 群馬グリーンウイングス vs. NECレッドロケッツ川崎(12/26) 女子 東地区 第10節 【限定】大同生命SVリーグ 2026-27｜視聴画面 - J Sports オンデマンド
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: AWS Ambassador Global Summit 2025 - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 「KT App 2026-27年末年始キャンペーン」開催！人気タイトルのグッズが満載のプレゼント＆KT Appくじ、連携ウィークリーミッションポイントも期間限定で2倍に - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: コーエーテクモホールディングス[3635]の株価・株主優待など。 - 日本経済新聞
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: (株)コーエーテクモホールディングス【3635】：株主優待 - Yahoo!ファイナンス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: ライフドリンク カンパニー（2585）の業績・財務｜LIMO＆ファイナンス｜専門家と実務家が発信する金融経済ニュースサイト - LIMO | くらしとお金の経済メディア
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: (株)三越伊勢丹ホールディングス【3099】：株主優待 - Yahoo!ファイナンス
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [水戸証券]: 水戸証券（8622）の業績・財務｜LIMO＆ファイナンス｜専門家と実務家が発信する金融経済ニュースサイト - LIMO | くらしとお金の経済メディア
  - New company event detected for 水戸証券.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [水戸証券]: マーケット速報 - 山陽新聞
  - New company event detected for 水戸証券.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [水戸証券]: 水戸証券(株)【8622】：決算情報 - Yahoo!ファイナンス
  - New company event detected for 水戸証券.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス(株)【6965】：今の株価の理由は？値動きの背景をAIが解説 - Yahoo!ファイナンス
  - New company event detected for 浜松ホトニクス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 特集「謎多き浜ホト」まとめ読み 光でゲームチェンジ - 日本経済新聞
  - New company event detected for 浜松ホトニクス.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
