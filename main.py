from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import os

app = FastAPI(title="Phishing Email Detection API")

# Allow frontend apps to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = "phishing-model.joblib"
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"{MODEL_PATH} not found. Run 'python train.py' first.")

model = joblib.load(MODEL_PATH)

class EmailInput(BaseModel):
    subject: str = ""
    body: str

@app.get("/")
def home():
    return {"status": "ok", "message": "Phishing Email Detection API is running!"}

@app.post("/predict")
def predict_email(data: EmailInput):
    try:
        full_text = f"{data.subject} {data.body}".strip()
        if not full_text:
            raise HTTPException(status_code=400, detail="Email text cannot be empty.")

        prediction = int(model.predict([full_text])[0])
        proba = model.predict_proba([full_text])[0]
        phishing_prob = float(proba[1]) * 100  # Probability of being fake/phishing

        return {
            "is_phishing": bool(prediction == 1),
            "label": "FAKE / PHISHING" if prediction == 1 else "REAL / LEGITIMATE",
            "phishing_probability": round(phishing_prob, 2),
            "safe_probability": round(100 - phishing_prob, 2),
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
