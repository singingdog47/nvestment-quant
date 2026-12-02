# Exception Alerts v1.9.1

Generated: 2026-12-02T06:49:11+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 6
- WATCH: 10
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_BUYBACK [東京海上ホールディングス]: 東京海上ホールディングス[8766]：自己株式の取得状況および取得終了に関するお知らせ 2026年11月17日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for 東京海上ホールディングス.
- **WARNING** COMPANY_EVENT/EVENT_BUYBACK [水戸証券]: 水戸証券[8622]：自己株式の取得状況および取得終了に関するお知らせ 2026年11月24日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for 水戸証券.
- **WARNING** COMPANY_EVENT/EVENT_DIVIDEND [水戸証券]: 水戸証券(8622)、4期連続となる「増配」を発表し、配当利回り5.9％に！ 年間配当は4年で3.0倍に増加、2026年3月期は前期比13円増の｢1株あたり43円｣に！ - ダイヤモンド・オンライン
  - New company event detected for 水戸証券.
- **WARNING** COMPANY_EVENT/EVENT_EARNINGS [コーエーテクモホールディングス]: コーエーテクモホールディングス[3635]：令和９年３月期 第２四半期（中間期）決算短信〔日本基準〕（連結） 2026年10月26日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for コーエーテクモホールディングス.
- **WARNING** COMPANY_EVENT/EVENT_GUIDANCE [ほくほくフィナンシャルグループ]: ほくほくフィナンシャルグループ、金利上昇で28年3月期純利益目標を840億円に上方修正 - Tokyo Brief
  - New company event detected for ほくほくフィナンシャルグループ.
- **WARNING** VOLATILITY/TREASURY_VOLATILITY_SHOCK: Treasury yield volatility is unusually high
  - The official-Treasury realized-yield-volatility proxy is at or above its 90th percentile. It is not ICE MOVE.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: 【にじさんじ】フレン・E・ルスタリオ 1st Mini Album『FACETS』本日発売&デジタルリリース開始！フレン・E・ルスタリオ&楽曲クリエイターコメント公開&デジタル配信キャンペーンも開始！ - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 観葉植物の復活・カフェの接客…NECグループが拓く障がい者雇用の新しい形 : NEC Stories - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: Lifedrink Company, Inc.株価予想：今日、明日、来週 (2585/JPY) - Traders Union
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 三越伊勢丹（3099）、2027年3月期1Qは営業利益21%増の好決算。それでも株価は下落（LIMO） - Yahoo!ニュース
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 三越伊勢丹ホールディングス[3099]：2027年3月期 第2四半期（中間期）決算説明資料 2026年11月13日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 株式会社三越伊勢丹ホールディングスが、クラウドサービスのセキュリティ信用評価「Assuredクラウド評価」を導入 - Assured（アシュアード）
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業(株)【4063】：今の株価の理由は？値動きの背景をAIが解説 - Yahoo!ファイナンス
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業（4063）｜LIMO＆ファイナンス｜専門家と実務家が発信する金融経済ニュースサイト - LIMO | くらしとお金の経済メディア
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業の60代後半、担当部長級の年収は？【1万件の口コミ情報データ】 - ダイヤモンド・オンライン
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 【新NISAの残り枠】東京海上は分割で100株89万円台→「5万9570円」に。NTTなど10万円以下の大型株4銘柄（LIMO） - Yahoo!ニュース
  - New company event detected for 東京海上ホールディングス.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
