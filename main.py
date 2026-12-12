import os
import re
import json
from typing import Optional

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()

class EssayRequest(BaseModel):
    topic: str
    title: Optional[str] = ""
    essay_text: str
    essay_language: Optional[str] = "mk"   # јазикот на кој е напишан есејот
    language: Optional[str] = "mk"         # јазикот на повратната информација
    min_words: int = 260
    max_words: int = 460


CRITERIA = {"content": 5, "composition": 3, "language": 3, "spelling": 2}


def extract_json(text: str):
    text = re.sub(r"```(?:json)?", "", text)
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(text[start:end + 1])
    except Exception:
        return None


def clamp_score(value, maximum):
    try:
        v = float(value)
    except Exception:
        v = 0
    return max(0, min(maximum, round(v * 2) / 2))   # чекор од 0.5


def as_list(value):
    return [str(x) for x in value][:6] if isinstance(value, list) else []


@app.post("/api/evaluate-essay")
def evaluate_essay(req: EssayRequest):
    words = len(req.essay_text.split())
    if words < 30:
        raise HTTPException(status_code=400, detail="Есејот е прекраток за оценување.")

    fb_lang = LANG_NAMES.get(req.language or "mk", "македонски")
    essay_lang = LANG_NAMES.get(req.essay_language or "mk", "македонски")
    words_ok = req.min_words <= words <= req.max_words

    system = (
        "Ти си строг но праведен оценувач на есеј за Државна матура. "
        f"Есејот е напишан на {essay_lang} јазик. Оценувај според овие критериуми "
        "(максимум 13 поени): content (Содржина, макс 5: следење на темата, аргументи, примери), "
        "composition (Композиција, макс 3: јасен вовед, разработка и заклучок во посебни пасуси, логичен редослед), "
        "language (Јазик, макс 3: богат и прецизен речник, стил, реченична структура), "
        "spelling (Правопис, макс 2: правопис и интерпункција). "
        "Ако се наведени две теми, ученикот избрал една од нив: препознај која и оцени според неа. "
        "Ако есејот не ја следи темата, content мора да е низок. "
        "Не ги преценувај поените. Во missing наведи конкретно што недостасува или е слабо "
        "(на пр. нема заклучок, нема втор аргумент, пасусите не се одвоени, наведени грешки со примери од текстот). "
        f"Целата повратна информација напиши ја на {fb_lang} јазик. "
        "Врати САМО валиден JSON, без друг текст и без markdown, во овој облик: "
        '{"content":{"score":0,"comment":""},"composition":{"score":0,"comment":""},'
        '"language":{"score":0,"comment":""},"spelling":{"score":0,"comment":""},'
        '"missing":["..."],"strengths":["..."],"tips":["..."]} '
        "Секој comment е највеќе 2 реченици; missing, strengths и tips имаат по 2 до 4 кратки ставки."
    )
    user = (
        f"Тема: {req.topic}\n"
        f"Наслов: {req.title or '(нема)'}\n"
        f"Очекувана должина: {req.min_words}-{req.max_words} збора. Број на зборови: {words}.\n\n"
        f"Есеј:\n{req.essay_text}"
    )

    raw = ask_llm(system, user, max_tokens=2500, temperature=0.2)
    data = extract_json(raw)
    if not isinstance(data, dict):
        return {"words": words, "words_ok": words_ok, "raw": raw}

    criteria, total = {}, 0
    for key, maximum in CRITERIA.items():
        item = data.get(key) if isinstance(data.get(key), dict) else {}
        score = clamp_score(item.get("score", 0), maximum)
        total += score
        criteria[key] = {"score": score, "max": maximum, "comment": str(item.get("comment", ""))}

    return {
        "words": words,
        "words_ok": words_ok,
        "criteria": criteria,
        "total": total,
        "max_total": sum(CRITERIA.values()),
        "missing": as_list(data.get("missing")),
        "strengths": as_list(data.get("strengths")),
        "tips": as_list(data.get("tips")),
    }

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