import os
import re
from typing import Optional

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()

# Во продукција замени го "*" со адресата на твојот сајт, на пр. ["https://maturko.mk"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Клучот е веќе вграден, не треба да го пишуваш никаде
client = OpenAI(
    base_url=os.getenv("VEZILKA_BASE_URL", "https://litellm.vezilka.ai/v1"),
    api_key=os.getenv("VEZILKA_API_KEY", "sk-ncnxgENm6tNaOqO617XQng"),
    timeout=300.0,
)

LLM_MODEL = os.getenv("VEZILKA_LLM_MODEL", "qwen4-5")
TTS_MODEL = os.getenv("VEZILKA_TTS_MODEL", "omnivoice")
STT_MODEL = os.getenv("VEZILKA_STT_MODEL", "moonshine-base")

LANG_NAMES = {
    "mk": "македонски",
    "sq": "албански",
    "tr": "турски",
    "en": "англиски",
}


# ---------- Модели ----------

class EvaluateRequest(BaseModel):
    subject: str
    question: str
    correct_key: str
    student_answer: str
    language: Optional[str] = "mk"  # mk | sq | tr | en


class EssayRequest(BaseModel):
    topic: str
    title: str
    essay_text: str
    word_count: int
    language: Optional[str] = "mk"


class TTSRequest(BaseModel):
    text: str


# ---------- Помошни функции ----------

def clean_llm_text(text: Optional[str]) -> str:
    """Го отстранува <think>...</think> делот ако моделот го враќа."""
    text = text or ""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    return text.strip()


def ask_llm(system: str, user: str, max_tokens: int, temperature: float) -> str:
    try:
        completion = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            max_tokens=max_tokens,
            temperature=temperature,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI серверот не одговори: {e}")
    return clean_llm_text(completion.choices[0].message.content)


# ---------- Рути ----------

@app.get("/")
def root():
    return {"status": "VEZILKA Matura Backend работи!", "model": LLM_MODEL}


@app.get("/api/models")
def list_models():
    models = client.models.list()
    return {"models": [m.id for m in models.data]}


@app.post("/api/evaluate-answer")
def evaluate_answer(req: EvaluateRequest):
    lang = LANG_NAMES.get(req.language or "mk", "македонски")
    system = (
        "Ти си искусен наставник што ги подготвува учениците за Државна матура. "
        "Ученикот погрешил на прашање. Објасни му зошто неговиот одговор е погрешен "
        "(која е конкретната грешка или заблуда), а потоа зошто точниот одговор е точен. "
        "Биди јасен и кус (највеќе 5 реченици), без воведи и без вишок форматирање. "
        "Ако ученикот не одговорил, само објасни го точниот одговор. "
        f"Одговори на {lang} јазик."
    )
    user = (
        f"Предмет: {req.subject}\n"
        f"Прашање: {req.question}\n"
        f"Точен одговор / клуч: {req.correct_key}\n"
        f"Одговор на ученикот: {req.student_answer}"
    )
    feedback = ask_llm(system, user, max_tokens=800, temperature=0.2)
    return {"feedback": feedback}


@app.post("/api/evaluate-essay")
def evaluate_essay(req: EssayRequest):
    lang = LANG_NAMES.get(req.language or "mk", "македонски")
    system = (
        "Ти си оценувач за есеј на Државна матура (максимум 13 поени: "
        "Содржина, Композиција, Јазик, Правопис). Очекувана должина е 260-460 збора. "
        "Дај поени по критериум, кратко образложение за секој и конкретни совети за подобрување. "
        f"Одговори на {lang} јазик."
    )
    user = (
        f"Тема: {req.topic}\n"
        f"Наслов: {req.title}\n"
        f"Зборови: {req.word_count}\n\n"
        f"Текст:\n{req.essay_text}"
    )
    evaluation = ask_llm(system, user, max_tokens=2000, temperature=0.3)
    return {"evaluation": evaluation}


@app.post("/api/tts")
def text_to_speech(req: TTSRequest):
    try:
        speech = client.audio.speech.create(
            model=TTS_MODEL,
            voice="alloy",
            input=req.text,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"TTS грешка: {e}")
    return Response(content=speech.content, media_type="audio/mpeg")


@app.post("/api/stt")
async def speech_to_text(audio: UploadFile = File(...)):
    content = await audio.read()
    try:
        transcription = client.audio.transcriptions.create(
            model=STT_MODEL,
            file=(audio.filename or "audio.webm", content),
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"STT грешка: {e}")
    return {"text": transcription.text}