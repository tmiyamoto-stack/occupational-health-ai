# occupational-health-ai

産業保健におけるAI活用のための実践的なワークフロー、テンプレート、実装メモをまとめるリポジトリです。  
Practical AI workflows, templates, and implementation notes for occupational health.

## 概要 / Overview

このリポジトリでは、産業保健や医療系業務でAIを実務に落とし込む方法を整理していきます。  
This repository documents practical ways to use AI in occupational health and healthcare operations.

目的は、AIを単に紹介することではなく、現場で繰り返し使える運用方法を形にすることです。  
The goal is not to showcase AI for its own sake, but to build repeatable workflows for real practice.

対象とするテーマは主に以下です。  
The main focus areas include:

- 産業医面談記録の下書き支援 / Drafting occupational physician interview records
- 保健指導記録の要約 / Summarizing health guidance notes
- 社内レポート作成の効率化 / Creating internal reports faster
- 定型文書の標準化 / Standardizing routine documentation
- 安全性を意識したAI運用設計 / Building safer operational workflows around AI use

## 対象読者 / Who This Is For

- 産業医 / Occupational physicians
- 保健師 / Public health nurses
- 医療職でAI活用を検討している方 / Healthcare professionals exploring AI in practice
- 医療・健康経営領域の業務改善担当者 / Teams working on healthcare operations and health management
- AI導入を検討している組織 / Organizations considering AI-enabled workflow design

## このリポジトリで公開する内容 / What Will Be Shared Here

- ワークフロー例 / Workflow examples
- プロンプトテンプレート / Prompt templates
- 文書構成のひな形 / Documentation structures
- サンプルコードや小さな補助ツール / Sample code and small utilities
- 実運用を踏まえた実装メモ / Implementation notes from real-world experiments

なお、センシティブな運用ノウハウ、顧客ごとのカスタマイズ要素、高精度化のための内部ロジックなどは非公開にする場合があります。  
Some parts will remain private when they involve sensitive operational know-how, client-specific customization, or higher-precision internal logic.

## 初期テーマ / Initial Themes

1. 産業医面談記録のAI下書き支援 / AI-assisted drafting for occupational health interview records
2. 保健指導記録の要約テンプレート / Summarization templates for health guidance documentation
3. 健康経営関連レポートのドラフト作成 / Report drafting workflows for health management activities
4. 医療・産業保健領域における安全なAI利用ルール / Practical rules for safe AI use in medical and occupational health settings

## リポジトリの方針 / Repository Principles

- 実務性を優先する / Practical over theoretical
- 再利用性を重視する / Reusable over one-off
- 過剰設計を避ける / Simple over overengineered
- 安全性を前提にする / Safety-aware by default

## 想定構成 / Planned Structure

```text
occupational-health-ai/
├── .gitignore
├── README.md
├── docs/
├── workflows/
├── templates/
├── examples/
└── examples/soap-draft-demo/
```

現在追加済みの公開物:
Currently added public materials:

- [docs/public-release-scope.md](docs/public-release-scope.md)
- [docs/README.md](docs/README.md)
- [docs/soap-draft-app-overview.md](docs/soap-draft-app-overview.md)
- [workflows/README.md](workflows/README.md)
- [examples/soap-draft-demo/README.md](examples/soap-draft-demo/README.md)

## 公開運用メモ / Public Repo Notes

このフォルダには内部メモも保存していますが、公開対象ではありません。`BUSINESS_PLAN.md`、`account_profiles.md`、`.docx` は `.gitignore` に追加済みです。  
This folder also contains internal notes, but they are not part of the public repository. `BUSINESS_PLAN.md`, `account_profiles.md`, and `.docx` files are excluded in `.gitignore`.

## 最初に公開する予定の成果物 / First Public Artifact

最初の公開テーマは以下を予定しています。  
The first planned artifact is:

`産業医面談記録のAI下書きテンプレート / AI draft template for occupational health interview records`

含める内容は以下です。  
It will include:

- 背景とユースケース / Background and use case
- 基本的な運用フロー / Basic workflow
- 入出力サンプル / Sample input and output
- 運用上の注意点 / Operational cautions
- 応用例 / Possible extensions

関連ファイルはこちらです。  
Related files:

- [docs/occupational-health-interview-ai-draft-template.md](docs/occupational-health-interview-ai-draft-template.md)
- [templates/occupational-health-interview-record-template.md](templates/occupational-health-interview-record-template.md)

## 注意事項 / Notes

このリポジトリは、教育・業務設計のための情報提供を目的としています。  
This repository is for educational and operational design purposes.

医療アドバイス、法的助言、患者ごとの臨床判断を提供するものではありません。  
It does not provide medical advice, legal advice, or patient-specific clinical decision support.

実際の職場情報や医療情報を扱う場合は、個人情報保護、セキュリティ、所属組織のルールを最優先にしてください。  
When handling real workplace or medical information, privacy, security, and organizational rules must come first.

## 関連チャネル / Related Channels

- X: `@WithDrAI`
- note: `healthai`

## ステータス / Status

現在準備中です。今後、テンプレートとワークフロー文書を順次追加します。  
Work in progress. The first templates and workflow documents will be added next.
