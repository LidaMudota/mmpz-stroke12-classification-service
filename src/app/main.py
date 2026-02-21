from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from .schemas import PredictRequest, PredictResponse

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "model.joblib"

app = FastAPI(title="Stroke12 Service")


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("model.joblib не найден. Сначала выполните обучение.")
    return joblib.load(MODEL_PATH)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    try:
        payload = load_model()
        pipe = payload["pipeline"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    df = pd.DataFrame([req.model_dump()])

    try:
        proba = float(pipe.predict_proba(df)[:, 1][0])
        pred = int(proba >= 0.5)
        return PredictResponse(stroke_pred=pred, stroke_proba=proba)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))