import os
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(
    base_url=os.getenv("VEZILKA_BASE_URL", "https://litellm.vezilka.ai/v1"),
    api_key=os.getenv("VEZILKA_API_KEY", "sk-ncnxgENm6tNaOqO617XQng"),
    timeout=300.0
)
LLM_MODEL = os.getenv("VEZILKA_LLM_MODEL", "qwen4-5")
TTS_MODEL = os.getenv("VEZILKA_TTS_MODEL", "omnivoice")
STT_MODEL = os.getenv("VEZILKA_STT_MODEL", "moonshine-base")


class EvaluateRequest(BaseModel):
    subject: str
    question: str
    correct_key: str
    student_answer: str


class EssayRequest(BaseModel):
    topic: str
    title: str
    essay_text: str
    word_count: int


class TTSRequest(BaseModel):
    text: str


@app.get("/")
def root():
    return {"status": "VEZILKA Matura Backend работи!", "model": LLM_MODEL}


@app.get("/api/models")
def list_models():
    models = client.models.list()
    return {"models": [m.id for m in models.data]}


@app.post("/api/evaluate-answer")
def evaluate_answer(req: EvaluateRequest):
    completion = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "Ти си оценувач на Државниот испитен центар. Спореди го одговорот на ученикот со клучот и дај краток, јасен повратен одговор на македонски."},
            {"role": "user", "content": f"Предмет: {req.subject}\nПрашање: {req.question}\nКлуч: {req.correct_key}\nОдговор на ученикот: {req.student_answer}"}
        ],
        max_tokens=32000,
        temperature=0.2
    )
    return {"feedback": completion.choices[0].message.content}


@app.post("/api/evaluate-essay")
def evaluate_essay(req: EssayRequest):
    completion = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "Ти си оценувач за есеј на Државна матура 2026 (максимум 13 поени: Содржина, Композиција, Јазик, Правопис). 260-460 збора без одземање поени."},
            {"role": "user", "content": f"Тема: {req.topic}\nНаслов: {req.title}\nЗборови: {req.word_count}\n\nТекст:\n{req.essay_text}"}
        ],
        max_tokens=32000,
        temperature=0.3
    )
    return {"evaluation": completion.choices[0].message.content}


@app.post("/api/tts")
def text_to_speech(req: TTSRequest):
    speech = client.audio.speech.create(
        model=TTS_MODEL,
        voice="alloy",
        input=req.text
    )
    return Response(content=speech.content, media_type="audio/mpeg")


@app.post("/api/stt")
async def speech_to_text(audio: UploadFile = File(...)):
    content = await audio.read()
    transcription = client.audio.transcriptions.create(
        model=STT_MODEL,
        file=(audio.filename or "audio.webm", content)
    )
    return {"text": transcription.text}
