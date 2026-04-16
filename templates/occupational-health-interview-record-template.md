# 産業医面談記録テンプレート（公開版） / Occupational Health Interview Record Template (Public Version)

## 位置づけ / Positioning

このファイルは公開用の骨組みテンプレートです。  
This file is a public-facing skeleton template.

実運用で使う詳細なプロンプト設計、精度向上のための調整、ケース別の細かな書き分けは含めていません。  
It does not include detailed prompt design, optimization logic, or case-specific tuning used in production.

## 出力構成 / Output Structure

以下の見出しで整理する想定です。  
The output is expected to follow these headings.

1. 面談概要 / Interview Overview
2. 主訴・相談内容 / Main Concern
3. 現在の状況 / Current Status
4. 面談で確認した事項 / Key Findings
5. 対応方針 / Proposed Plan
6. フォローアップ事項 / Follow-up Items

## 基本ルール / Basic Rules

- 事実と推測を分ける / Separate facts from assumptions
- 不明な点は不明とする / Mark unclear points as unknown
- 面談で確認していない内容を補完しない / Do not invent details not discussed in the interview

## 入力例 / Example Input

```text
- 定期面談
- 最近1か月、残業が増えて疲れやすい
- 夜中に目が覚めることがある
- 本人は休職希望なし
- 次回も状況確認予定
```

## 出力例 / Example Output

```text
1. 面談概要 / Interview Overview
- 定期面談として実施。勤務状況と体調変化について確認した。

2. 主訴・相談内容 / Main Concern
- 本人より、疲労感について相談があった。

3. 現在の状況 / Current Status
- 残業増加と夜間覚醒に関する発言があった。

4. 面談で確認した事項 / Key Findings
- 現時点で休職希望は示されていない。

5. 対応方針 / Proposed Plan
- 状況の継続確認を行う。

6. フォローアップ事項 / Follow-up Items
- 次回面談でも経過を確認する。
```

## 注意 / Note

この公開版は構造例の共有を目的としています。  
This public version is intended to share only the structural example.

詳細版や運用上のノウハウは公開対象に含めていません。  
Detailed versions and operational know-how are intentionally not included in the public release.
