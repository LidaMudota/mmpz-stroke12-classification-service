from pydantic import BaseModel
from typing import Optional


class PredictRequest(BaseModel):
    gender: Optional[str] = None
    age: float
    hypertension: int
    heart_disease: int
    ever_married: Optional[str] = None
    work_type: Optional[str] = None
    Residence_type: Optional[str] = None
    avg_glucose_level: float
    bmi: Optional[float] = None
    smoking_status: Optional[str] = None


class PredictResponse(BaseModel):
    stroke_pred: int
    stroke_proba: float