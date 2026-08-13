from pathlib import Path

import joblib
from fastapi import APIRouter

from db.shema import BankData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "bank_model.pkl")
scaler = joblib.load(MODELS / "bank_scaler.pkl")


@router.post("/bank/predict")
async def predict(data: BankData):
    d = data.model_dump()
    status = d.pop("person_home_ownership").upper()

    features = list(d.values()) + [int(status == x) for x in ["OTHER", "OWN", "RENT"]]
    scaled = scaler.transform([features])
    return {"prediction": int(model.predict(scaled)[0])}
