# 産業医面談記録のAI下書きテンプレート / AI Draft Template for Occupational Health Interview Records

## 目的 / Purpose

このドキュメントは、産業医面談記録をAIで下書きする際の公開向け骨組みを示すものです。  
This document shows a public-facing framework for using AI to draft occupational health interview records.

目的は、記録構造の考え方を共有することであり、実運用で使う完全版のノウハウを公開することではありません。  
Its purpose is to share the structural idea, not to disclose the full production-grade workflow or know-how.

## 想定ユースケース / Intended Use Case

- 面談メモから下書きを作る流れを理解する  
  Understand the basic flow from interview notes to draft output
- 記録の見出し構成を揃える  
  Standardize the documentation structure
- 公開可能な最小構成を参考にする  
  Refer to a minimal public-safe example

## 公開版で共有する範囲 / What the Public Version Shares

- 基本的な見出し構成  
  Basic heading structure
- 入力例  
  Example input
- 出力例  
  Example output
- 運用上の一般的な注意点  
  General operational cautions

## 公開版で共有しない範囲 / What the Public Version Does Not Share

- 実運用で使う詳細プロンプト  
  Detailed prompts used in production
- ケースごとの書き分けルール  
  Case-specific branching rules
- 精度を上げるための内部調整  
  Internal optimization for higher accuracy
- 記録以外の派生文書生成ロジック  
  Logic for generating downstream documents

## 推奨ワークフロー / Recommended Workflow

1. 面談メモを箇条書きで整理する  
   Organize interview notes into bullet points
2. 必要に応じて識別情報を伏せる  
   Remove identifiers when necessary
3. 定めた見出し構成でAIに下書きを作らせる  
   Ask AI to draft using the chosen structure
4. 人が内容確認と修正を行う  
   Have a human review and revise the content
5. 正式様式に転記する  
   Transfer the result into the official format

## 注意点 / Cautions

- AI出力をそのまま正式記録にしない  
  Do not use raw AI output as the final official record
- 実データを扱う前に情報管理ルールを確認する  
  Confirm data handling rules before using real information
- 緊急性の高いケースでは通常の臨床・産業保健判断を優先する  
  In urgent cases, prioritize standard clinical and occupational health judgment

## 関連ファイル / Related File

- [テンプレート本体 / Template File](../templates/occupational-health-interview-record-template.md)
