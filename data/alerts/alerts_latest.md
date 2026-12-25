# Exception Alerts v1.9.1

Generated: 2026-12-25T14:50:03+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 3
- WATCH: 16
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_DIVIDEND [東京海上ホールディングス]: 5年前「東京海上ホールディングス株」を“130万円分”購入したら「評価額600万円」に！「株価は横ばいでも配当をもらえれば」のはずが、配当も“2.5倍”で「年14万5300円」…なぜ株価4～5倍に？「保険会社の特性」も確認（ファイナンシャルフィールド） - Yahoo!ニュース
  - New company event detected for 東京海上ホールディングス.
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ChroNoiR ニューシングルのタイトルが「白夜城」に決定！ジャケット写真、収録内容、店舗別オリジナル特典デザインを一挙公開！ | ANYCOLOR株式会社のプレスリリース - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ＡＮＹＣＯＬＯＲ(株)【5032】：決算情報 - Yahoo!ファイナンス
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: ショップチャンネル、30周年イヤーはいよいよクライマックスへ！ - Excite エキサイト
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、「INFOBAR ZERO」の海外展開を目指すと発表 - CNET Japan
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 世界の通信政策分析から変化の兆しを読み解く 経営判断を支えるシンクタンク部門の専門性 - 株式会社KDDI総合研究所
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、「INFOBAR ZERO」発売 通話・SMS特化の“ダムフォン” - Impress Watch
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 【バレー】NEC川崎にアウェイで2連勝のAstemo・上坂瑠子主将「全員で役割を全うできた」SV女子（バレーボールマガジン） - Yahoo!ニュース
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: テクノロジーの社会実装を加速するNECの技術戦略 ～「革新」と「安心」の未来へ～ - NEC wisdom
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 信頼できるAIで、事業は進化する : BluStellar AI - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: ほくほくフィナンシャルグループ 様 「ほくぎんスポーツ応援定期預金」実施についてのお知らせ - カターレ富山公式ウェブサイト
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: ほくほくフィナンシャルグループ[8377]：コーポレート・ガバナンスに関する報告書 2026/12/25 2026年12月25日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: IPF JAPAN 2026で発見した！ゴム関連企業の技術・製品／信越化学工業 - ゴム報知新聞ＮＥＸＴ
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業、2027年3月期1Qは営業利益+4%。半導体は+23%増益、塩ビは▲34%、綱引きの決算をどう捉える？ - LIMO | くらしとお金の経済メディア
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 東京海上ホールディングスが「1株→15株」の株式分割を発表、最低投資額は70万円台から5万円台に。上場来初の株主優待も同時導入 - LIMO | くらしとお金の経済メディア
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [水戸証券]: 【株式】ソニーグループが続落 水戸証券は投資判断を「A」から「B+」に格下げ - gamebiz【ゲームビズ】
  - New company event detected for 水戸証券.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
