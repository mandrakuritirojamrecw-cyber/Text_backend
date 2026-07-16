from fastapi import FastAPI
from pydantic import BaseModel
from deep_translator import GoogleTranslator

app = FastAPI(title="Text Translator API")

class TranslateRequest(BaseModel):
    text: str
    source_language: str
    target_language: str

@app.get("/")
def home():
    return {"message": "Text Translator API Running"}

@app.post("/translate")
def translate(req: TranslateRequest):
    translated = GoogleTranslator(
        source=req.source_language,
        target=req.target_language
    ).translate(req.text)

    return {
        "original": req.text,
        "translated": translated
    }