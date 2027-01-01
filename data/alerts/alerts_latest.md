# Exception Alerts v1.9.1

Generated: 2027-01-01T02:47:06+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 1
- WATCH: 8
- INFO: 0

## Alerts
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじより新年の幕開けを彩る新グッズが2027年1月1日(金・祝)12時より発売！期間限定で送料負担キャンペーンも同時開催！ | ANYCOLOR株式会社のプレスリリース - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDI TVCM「Spark Your Journey」篇 15秒 - YouTube - Howl.Link
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 約200体のAI社員を人が統治する「AI-Workforce Intelligence Operations Center」の運用を開始 - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC、AI社員237体を人が統治 運用センター「AIOC」始動 年度末1000体視野 - 電波新聞デジタル
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: ほくほくフィナンシャルグループ【8377】 希薄化後一株あたり利益の推移 - ストレイナー
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 画像2 / 5＞【69%OFFで3099円！Amazon特選タイムセール】ベストセラー1位の電熱ベスト！通勤・通学・屋外作業・雪山で大活躍 - ウォーカープラス
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 〈信越化学工業直江津工場１００年〉１９８０年ごろ～２０２６年 世界需要を支える供給拠点へ 半導体、セルロースで投資続く - 上越タイムス社
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 信越化学工業、浸水防止用シートを開発 - リフォーム産業新聞
  - New company event detected for 信越化学工業.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
