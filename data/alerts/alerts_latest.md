# Exception Alerts v1.9.1

Generated: 2026-12-30T15:15:09+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 5
- WATCH: 14
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_BUYBACK [NEC]: レキット、4.25億ドル和解でNEC訴訟リスクを軽減 自社株買いを停止 - BigGo ファイナンス
  - New company event detected for NEC.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Mechanics Bancorp - Class A Common Stock]: SEC 8-K filing
  - New company event detected for Mechanics Bancorp - Class A Common Stock.
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/LIQUIDITY_WEAK: Market liquidity is weak
  - Liquidity component fell below 25/100.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじより新年の幕開けを彩る新グッズが2027年1月1日(金・祝)12時より発売！期間限定で送料負担キャンペーンも同時開催！ | ANYCOLOR株式会社のプレスリリース - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ、「にじさんじ」新春グッズ７シリーズを元日発売、送料負担キャンペーンも - 企業情報オンライン
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: ＦＯＯＤ＆ＬＩＦＥ ＣＯＭＰＡＮＩＥＳ[3563]：独立役員届出書 2026年12月11日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: FOOD & LIFE COMPANIES（3563）の業績・財務｜LIMO＆ファイナンス｜専門家と実務家が発信する金融経済ニュースサイト - LIMO | くらしとお金の経済メディア
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: 今年1年のご褒美に。今日も、スシろー！「特ネタ大とろ」がなんと半額！税込180円～で登場 “あわび”は税込110円～、“生本ずわい蟹”も税込150円～！ | 株式会社FOOD & LIFE COMPANIESのプレスリリース - PR TIMES
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: 「スシロー」のFOOD & LIFE COMPANIES、11月の既存店客数は▲1.6％で株価が9％超安。株主優待は100株で年2,200円分 - Yahoo!ニュース
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: FOOD & LIFE COMPANIESが反発、前日比1.46%高の4923円で引ける - 재경일보
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: au以外でも使える？ 写真は送れる？ 「INFOBAR ZERO」でできること、できないこと - Spark Journal by KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 人混み「コミケ109」に挑むKDDIとソフトバンク　ネットワーク品質対策の内容を明らかに - ITmedia Mobile - ITmedia
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: マーケット速報 - 北國新聞
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業、浸水防止用シートを開発 - リフォーム産業新聞
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 東京海上ホールディングスが反発、前日比1.50%高の597.2円で引ける - 재경일보
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 東京海上ホールディングス(株)【8766】：株つぶやき - Yahoo!ファイナンス
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [水戸証券]: 水戸証券(株)【8622】：決算情報 - Yahoo!ファイナンス
  - New company event detected for 水戸証券.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
