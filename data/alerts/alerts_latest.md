# Exception Alerts v1.9.1

Generated: 2026-12-08T19:34:40+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 5
- WATCH: 18
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_FILING [DHT Holdings, Inc.]: SEC 6-K filing
  - New company event detected for DHT Holdings, Inc..
- **WARNING** COMPANY_EVENT/EVENT_FILING [Scorpio Tankers Inc. Common Shares]: SEC 6-K filing
  - New company event detected for Scorpio Tankers Inc. Common Shares.
- **WARNING** COMPANY_EVENT/EVENT_FILING [Scorpio Tankers Inc. Common Shares]: SEC 6-K filing
  - New company event detected for Scorpio Tankers Inc. Common Shares.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WARNING** VOLATILITY/TREASURY_VOLATILITY_SHOCK: Treasury yield volatility is unusually high
  - The official-Treasury realized-yield-volatility proxy is at or above its 90th percentile. It is not ICE MOVE.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: FOOD ＆ LIFE COMPANIES ‘うまいすし’ と ‘笑顔’ を世界へ【IR広告】 - トウシル
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI Open Innovation Fund V、エンタープライズ向け生成AIプラットフォームを開発・提供するカサナレに出資 | 2026年 | News - KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 【アナリスト予想】ＫＤＤＩ、27年3月期経常予想。対前週0.8%下降。(アイフィス株予報) - Yahoo!ファイナンス
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、ドローン向け通信が衛星直接通信に対応。圏外でも機体制御と動態情報を途切れさせない - デジコン
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI、ドローンを衛星直接通信に対応 携帯圏外での遠隔運航を2027年春から先行提供 - NOVAIST
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 石川真佑所属のエジザジュバシュがアジア女王・NEC川崎を圧倒 ！ 第1セットは25－7の大差【女子クラブ世界選手権】 - TBS NEWS DIG
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC川崎が石川真佑所属のエジザージュバシュに完敗 3セットで19被ブロック…【女子世界クラブ選手権】（バレーボールキング） - Yahoo!ニュース
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC、「Claude Code」を活用したモダナイゼーションサービスを提供開始 - CodeZine
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 『仁王３』DLC第二弾「天草大乱」発売直前公式生放送 - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 2027年3月25日(木)発売決定！本日より予約開始、PV及びゲーム概要公開＆公式サイトもオープン - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: (株)ライフドリンクカンパニー【2585】：今の株価の理由は？値動きの背景をAIが解説 - Yahoo!ファイナンス
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: ライフドリンクカンパニー、上期売上高26％増・営業利益12％増 飲料増産と自動販売機事業の拡大を推進 - みんかぶ
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: iQOO 16sとiQOO 16がマレーシアで発売：Snapdragon 8s Gen 4、7,650mAhバッテリー搭載、価格は3,099リンギットから - Vietnam.vn
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 出光興産と信越化学工業、CO2固定化材料配合のPVC材料を共同開発。日用品等活用分野拡大（2026.11） - 株式会社グリーンプロダクション
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: AIネイティブな現場へ。「人とAIの協業」で挑む東京海上ホールディングスの営業プロセス変革 - 電通デジタル
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス「サイコロは警戒水準ながら、相場の勢いは持続する公算」＝サイコロで読む(ウエルスアドバイザー) - Yahoo!ファイナンス
  - New company event detected for 浜松ホトニクス.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.
- **WATCH** VOLATILITY/VIX_WATCH: VIX requires monitoring
  - VIX exceeded the watch threshold.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
