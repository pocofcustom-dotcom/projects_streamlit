from pathlib import Path

import joblib
from fastapi import APIRouter

from db.shema import TitanicData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "titanic_model.pkl")
scaler = joblib.load(MODELS / "titanic_scaler.pkl")


@router.post("/titanic/predict")
async def predict(data: TitanicData):
    d = data.dict()

    sex = [1 if d.pop("sex") == "female" else 0]
    embarked = d.pop("embarked")
    embarked_flags = [1 if embarked == "Q" else 0, 1 if embarked == "S" else 0]

    features = list(d.values()) + sex + embarked_flags
    scaled = scaler.transform([features])
    pred = int(model.predict(scaled)[0])
    return {"prediction": pred}
