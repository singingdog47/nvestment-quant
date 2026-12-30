# Exception Alerts v1.9.1

Generated: 2026-12-30T02:45:07+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 3
- WATCH: 10
- INFO: 0

## Alerts
- **WARNING** COMPANY_EVENT/EVENT_FINANCING [コーエーテクモホールディングス]: コーエーテクモホールディングス[3635]：ストック・オプション（第13回新株予約権）の発行内容確定に関するお知らせ 2026年12月15日(適時開示) ：日経会社情報DIGITAL - 日本経済新聞
  - New company event detected for コーエーテクモホールディングス.
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: にじさんじから「Card Supply MODE+」グッズが登場！2027年1月1日(金・祝)12時より販売開始！ - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 世界の通信政策分析から変化の兆しを読み解く 経営判断を支えるシンクタンク部門の専門性 - 株式会社KDDI総合研究所
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 「KDDIのカーボンニュートラルへの取り組み」と題して、KDDI（株）市村 豪氏、兵田 聡氏によるセミナーを2023年4月19日（水）に開催!! - PR TIMES
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: 「AIに質問するだけのエンジニアに価値はない」 KDDI傘下、新卒向けAI研修資料を公開（1/2 ページ） - ITmedia
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: つくば市におけるLLMと画像分析技術を活用した防災・減災に関する実証実験の概要及びカメラ画像の取り扱いについて - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: NEC株が26年ぶり高値、サイバー攻撃懸念で買い 富士通も上昇 - 日本経済新聞
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 前場コメント No.2 ＮＥＣ、ＮＴＴ、商船三井、アドバンテ、ＨｉＪｏＪｏ、ゲンキードラ(トレーダーズ・ウェブ) - Yahoo!ファイナンス
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 北海道の食文化と大地に根ざした工芸が集結。日本橋三越本店「北海道展 2027」1月7日（木）から開催 - PR TIMES
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス主役へ 「光でなければ成り立たない」、V字回復の先 - 日経クロステック
  - New company event detected for 浜松ホトニクス.
- **WATCH** LIQUIDITY/LIQUIDITY_SOFT: Market liquidity is soft
  - Liquidity component fell below 40/100.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
