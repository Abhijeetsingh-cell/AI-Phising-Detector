# main.py
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from model import PhishingModel
from utils import heuristic_score

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
model = PhishingModel.load()

class Message(BaseModel):
    text: str


@app.post("/scan")
def scan_message(msg: Message):
    ml_prob = model.predict(msg.text)
    heuristic = heuristic_score(msg.text)

    final_score = min(1.0, ml_prob + heuristic * 0.15)

    return {
        "risk_score": round(final_score * 100, 2),
        "level": (
            "HIGH" if final_score > 0.7 else
            "MEDIUM" if final_score > 0.4 else
            "SAFE"
        )
    }