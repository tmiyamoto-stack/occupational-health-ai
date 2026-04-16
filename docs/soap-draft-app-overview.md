# SOAP記録下書きアプリ概要 / SOAP Draft App Overview

## 概要 / Overview

このドキュメントは、産業保健面談の文字メモや文字起こしから、SOAP形式の下書きを生成する公開向けサンプルアプリの概要です。  
This document describes a public-facing sample application that generates SOAP-format drafts from occupational health interview notes or transcripts.

## 目的 / Purpose

- 面談記録作成の時間短縮  
  Reduce documentation time
- 記録の構造の標準化  
  Standardize documentation structure
- AI活用の最小構成を共有  
  Share a minimal practical AI workflow

## 想定機能 / Intended Features

- 面談メモの入力  
  Input interview notes
- SOAP下書きの生成  
  Generate a SOAP draft
- 出力結果の手修正  
  Manually edit the output
- 注意事項を表示  
  Show safety and operational cautions

## 公開版と実運用版の違い / Difference Between Public and Production Versions

公開版では以下を省略または簡略化しています。  
The public version omits or simplifies the following:

- 本番認証  
  Production authentication
- クラウド保存  
  Cloud storage
- 学習データの蓄積  
  Example accumulation and learning loops
- モデル自動切替  
  Automatic model switching
- 組織固有の様式や内部ルール  
  Organization-specific formats and internal rules

## 入力から出力までの流れ / End-to-End Flow

1. 面談メモを貼り付ける  
   Paste interview notes
2. AIにSOAP形式の下書きを生成させる  
   Ask AI to generate a SOAP draft
3. 出力を確認して修正する  
   Review and revise the output
4. 所属先の正式様式に転記する  
   Transfer the result into the official organizational format

## 関連ファイル / Related Files

- [公開範囲 / Public Release Scope](public-release-scope.md)
- [テンプレート / Template](../templates/occupational-health-interview-record-template.md)
- [サンプルアプリ / Sample App](../examples/soap-draft-demo/README.md)
