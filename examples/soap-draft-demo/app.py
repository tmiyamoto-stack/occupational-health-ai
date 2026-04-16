import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import google.generativeai as genai


load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="SOAP Draft Demo")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class SoapDraftRequest(BaseModel):
    interview_notes: str


PROMPT = """あなたは産業保健業務を支援する記録作成アシスタントです。
You are an assistant that supports documentation in occupational health practice.

以下の面談メモをもとに、SOAP形式の下書きを作成してください。
Using the interview notes below, draft a SOAP-format note.

ルール:
- 事実と推測を分ける
- 不明な点は不明と記載する
- 面談で確認していない内容を補完しない
- 医療判断を断定しない
- 簡潔で読みやすい文体にする

見出し:
1. S
2. O
3. A
4. P

面談メモ:
{interview_notes}
"""


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/generate-soap")
def generate_soap(payload: SoapDraftRequest):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not set")

    notes = payload.interview_notes.strip()
    if not notes:
        raise HTTPException(status_code=400, detail="interview_notes is required")

    genai.configure(api_key=api_key)
    model_name = os.getenv("SOAP_MODEL", "gemini-2.5-flash")
    model = genai.GenerativeModel(model_name)
    response = model.generate_content(PROMPT.format(interview_notes=notes))

    return {
        "model": model_name,
        "soap_draft": response.text.strip(),
    }
