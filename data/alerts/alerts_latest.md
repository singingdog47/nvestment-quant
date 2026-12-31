# Exception Alerts v1.9.1

Generated: 2026-12-31T15:20:35+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 4
- WATCH: 17
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_DIVIDEND [三越伊勢丹ホールディングス]: (株)三越伊勢丹ホールディングス【3099】：配当情報 - Yahoo!ファイナンス
  - New company event detected for 三越伊勢丹ホールディングス.
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/LIQUIDITY_WEAK: Market liquidity is weak
  - Liquidity component fell below 25/100.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: 【特別広告：冬のおともににじさんじ】出会えたらラッキー！東京・大阪のタクシー車窓＆渋谷マークシティ ランタンディスプレイに「にじたうん 1ちょうめ」が2026年12月27日(日)より順次登場！ - ANYCOLOR株式会社
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: 目標は東京ドーム！ ANYCOLOR新プロジェクト「SHICS」発「SKI:PHIX」が拓く音楽特化の景色【デビュー配信レポート】 - QJWeb クイック・ジャパン ウェブ
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [FOOD & LIFE COMPANIES]: 【勝ち組？】FOOD & LIFE COMPANIES（あきんどスシロー）の就職偏差値･難易度と平均年収の企業研究【激務？やばい？】 - 就職偏差値.com
  - New company event detected for FOOD & LIFE COMPANIES.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 100人の物語を100本のCMに。日本中のあなたに確かな力を、KDDIの新たな決意 - Spark Journal by KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 270219 KDDIおもいでケータイ再起動 - ｔｙｓ テレビ山口
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 新たな一歩を応援するKDDI新CM！ 有村架純さん 菅田将暉さん 高橋文哉さんが初共演 - Spark Journal by KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 有村架純さん・菅田将暉さん・高橋文哉さんが豪華初共演！ KDDI新CM「Spark Your Journey」篇 2027年1月1日（金）より全国で放映開始 - 共同通信PRワイヤー
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: au・UQ mobile・povo、子ども向けフィルタリングを予告なく停止 再開未定 - CNET Japan
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC、約200体のAI社員を人が統治する「AI-Workforce Intelligence Operations Center」の運用を開始 - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 群馬グリーンウイングス vs. NECレッドロケッツ川崎(12/27) 女子 東地区 第10節 【限定】大同生命SVリーグ 2026-27｜視聴画面 - J Sports オンデマンド
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC Innovation Day 2026 開催 - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC株が26年ぶり高値、サイバー攻撃懸念で買い 富士通も上昇 - 日本経済新聞
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: マーケット速報 - 山陽新聞
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: コミックマーケット109出展！(12/29～31:東京国際展示場) - コーエーテクモゲームス
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: 【信越化学工業/4063】適正株価8,652円｜現金1.75兆円の実力 - YouTube
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 東京海上HD（8766）、2035年度に向け修正純利益約2倍を目指す 保険とソリューションを一体で提供するビジネスモデルへ - ログミーFinance
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス主役へ 「光でなければ成り立たない」、V字回復の先 - 日経クロステック
  - New company event detected for 浜松ホトニクス.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
