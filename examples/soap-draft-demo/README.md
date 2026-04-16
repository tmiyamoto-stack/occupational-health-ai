# SOAP Draft Demo

日本語: 産業保健面談のメモをもとに、SOAP形式の下書きを生成する最小構成の公開サンプルです。  
English: A minimal public sample that generates a SOAP-format draft from occupational health interview notes.

## 含まれるもの / Included

- FastAPI バックエンド  
  FastAPI backend
- 単一HTMLの簡易UI  
  Single-file HTML UI
- Gemini API を使った下書き生成例  
  Example SOAP draft generation with the Gemini API

## 含まれないもの / Not Included

- 本番認証  
  Production authentication
- クラウド保存  
  Cloud storage
- 学習機能  
  Learning or example accumulation
- リアルタイム文字起こし  
  Real-time transcription
- 本番運用向け監査やアクセス制御  
  Production-grade audit and access control

## 使い方 / Usage

```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app:app --reload
```

ブラウザで `http://127.0.0.1:8000` を開いてください。  
Open `http://127.0.0.1:8000` in your browser.

## 環境変数 / Environment Variables

- `GEMINI_API_KEY`: Gemini API key
- `SOAP_MODEL`: optional model name, default `gemini-2.5-flash`

## 注意 / Note

このサンプルは教育・検証目的です。  
This sample is intended for learning and experimentation.

実データを扱う前に、個人情報保護、セキュリティ、組織ルールを確認してください。  
Before using real data, confirm privacy, security, and organizational policies.
