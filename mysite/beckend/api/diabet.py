from pathlib import Path

import joblib
from fastapi import APIRouter

from db.shema import DiabetData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "diabet_model.pkl")


@router.post("/diabet/predict")
async def predict(data: DiabetData):
    features = list(data.model_dump().values())
    pred = int(model.predict([features])[0])
    return {"prediction": pred}
