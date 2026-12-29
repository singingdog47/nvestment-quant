# Exception Alerts v1.9.1

Generated: 2026-12-29T04:15:17+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 2
- WATCH: 16
- INFO: 0

## Alerts
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「MAIMOTO＆RIKIICHI -Imaginary Day Off-」グッズが登場 1/1 12時より販売開始 - PANORA
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ[5032]：2027年４月期 第２四半期決算説明資料 2026年12月9日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: 【2026年版】FOOD & LIFE COMPANIES 企業戦略│売上高5000億円突破へ、海外急成長、京樽譲渡で経営集中 - 流通ニュース
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 当社委託先bravesoft社への不正アクセスによる個人情報の漏えいに関するお詫びとお知らせ - KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 人混み「コミケ109」に挑むKDDIとソフトバンク　ネットワーク品質対策の内容を明らかに - ITmedia Mobile - ITmedia
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 人混み「コミケ109」に挑むKDDIとソフトバンク ネットワーク品質対策の内容を発表（ITmedia Mobile） - Yahoo!ニュース
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: コミケ109、携帯4社が通信網を総力戦 KDDIは8台増設、ドコモは首都圏初のTri-Band Massive MIMO - BigGo ファイナンス
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 政府プロジェクトで活躍するAWSエンジニアにインタビュー - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC跡地、一関市への土地引き渡しが完了 - 岩手日報
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: 株式会社ほくほくフィナンシャルグループと北海道との「こどもまんなか」の推進に係る連携と協力に関する協定 - 北海道のホームページ
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: (株)コーエーテクモホールディングス【3635】：決算情報 - Yahoo!ファイナンス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 2024年度「科学研究費助成事業」304件（6億3635万円）が採択 ｜明治大学 - Meiji NOW
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: 「安さのその先へ」──ライフドリンク カンパニーの成長を支える「脱付加価値戦略」とは - ECのミカタ
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 北海道の食文化と大地に根ざした工芸が集結。日本橋三越本店「北海道展 2027」1月7日（木）から開催 - PR TIMES
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: IPF JAPAN 2026で発見した！ゴム関連企業の技術・製品／信越化学工業 - ゴム報知新聞ＮＥＸＴ
  - New company event detected for 信越化学工業.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
