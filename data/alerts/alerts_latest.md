# Exception Alerts v1.9.1

Generated: 2026-12-25T02:37:44+00:00
Highest severity: **WARNING**

## Counts
- CRITICAL: 0
- WARNING: 3
- WATCH: 17
- INFO: 0

## Alerts
- **WARNING** DATA_QUALITY/NOT_ACTIONABLE: Data quality blocks investment conclusions
  - Data quality is not actionable; missing data must not be converted into buy/sell conclusions.
- **WARNING** LIQUIDITY/LIQUIDITY_WEAK: Market liquidity is weak
  - Liquidity component fell below 25/100.
- **WARNING** LIQUIDITY/THIN_LIQUIDITY: Thin liquidity flag active
  - Market Regime Engine reports thin_liquidity_flag=true.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ANYCOLOR]: ANYCOLORの新プロジェクト「SHICS」より、バーチャルボーイズグループ「SKI:PHIX」のデビュー記念グッズの販売が決定！ - PR TIMES
  - New company event detected for ANYCOLOR.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: au以外でも使える？ 写真は送れる？ 「INFOBAR ZERO」でできること、できないこと - Spark Journal by KDDI
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: インフラ点検のドローン拠点で、茂みのヒグマを発見。KDDIスマートドローン、北海道で常設ドローンポートによるクマの定期パトロールを推進 - デジコン
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDIが示す勤務間インターバル定着の道 導入義務化に高いハードル - 日本経済新聞
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [KDDI]: KDDIとVNPT、ベトナムでデジタルモバイルブランド提供開始［日系］ - VIETJOベトナムニュース
  - New company event detected for KDDI.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: 伝統的SIモデルへの挑戦--NEC子会社AIネイティブファクトリーが目指すシステム開発の「工場化」 - ZDNET Japan
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [NEC]: AWS re:Invent 2025 参加レポート - NEC
  - New company event detected for NEC.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ほくほくフィナンシャルグループ]: マーケット速報 - 山陽新聞
  - New company event detected for ほくほくフィナンシャルグループ.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [コーエーテクモホールディングス]: 2024年度「科学研究費助成事業」304件（6億3635万円）が採択 ｜明治大学 - Meiji NOW
  - New company event detected for コーエーテクモホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [ライフドリンク カンパニー]: ライフドリンクカンパニー（2585）、2027年3月期は増産+20％、増収+37％、営業増益+22％を目指す - ログミーFinance
  - New company event detected for ライフドリンク カンパニー.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: マーケット速報 - 山陽新聞
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [三越伊勢丹ホールディングス]: 北海道の食文化と大地に根ざした工芸が集結。日本橋三越本店「北海道展 2027」1月7日（木）から開催 - PR TIMES
  - New company event detected for 三越伊勢丹ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: IPF JAPAN 2026で発見した！ゴム関連企業の技術・製品／信越化学工業 - ゴム報知新聞ＮＥＸＴ
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [信越化学工業]: $信越化学工業 (ADR) (SHECY.US)$ 中国以外で希土類を保有しているのは一部のみ。99.99%の純度まで精製できないなら、残りは単に土や砂を採掘しているに過ぎない。 $クリティカル・メタルズ (CRML.US)$$USA・レア・アース (USAR.US)$$リアロイズ (ALOY.US)$$エナ - Moomoo
  - New company event detected for 信越化学工業.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 東京海上HD（8766）、2035年度に向け修正純利益約2倍を目指す 保険とソリューションを一体で提供するビジネスモデルへ - ログミーFinance
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [東京海上ホールディングス]: 設備保全DXのM2X、東京海上ホールディングスと資本業務提携 | 株式会社M2Xのプレスリリース - PR TIMES
  - New company event detected for 東京海上ホールディングス.
- **WATCH** COMPANY_EVENT/EVENT_DISCLOSURE [浜松ホトニクス]: 浜松ホトニクス主役へ 「光でなければ成り立たない」 - 日経テックフォーサイト - 日本経済新聞
  - New company event detected for 浜松ホトニクス.

## Governance
- Alerts are deterministic exception flags, not buy/sell signals.
- Missing values are never inferred.
- Only public-safe market/company data may be persisted by this module.
