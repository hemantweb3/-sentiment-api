from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextInput(BaseModel):
    text: str

@app.post("/analyze")
def analyze(data: TextInput):
    text = data.text.lower()

    if "love" in text:
        sentiment = "positive"
        confidence = 90
    elif "hate" in text:
        sentiment = "negative"
        confidence = 90
    else:
        sentiment = "neutral"
        confidence = 60

    return {
        "sentiment": sentiment,
        "confidence": confidence,
        "compound": 0.5 if sentiment=="positive" else -0.5 if sentiment=="negative" else 0,
        "summary": f"This text is {sentiment}",
        "emotions": {
            "joy": 70 if sentiment=="positive" else 10,
            "anger": 70 if sentiment=="negative" else 5,
            "fear": 10,
            "sadness": 20,
            "surprise": 30,
            "disgust": 5
        },
        "keywords": ["sample"],
        "topics": ["General"],
        "toxicity": "low",
        "sarcasm": False,
        "language": "English"
    }