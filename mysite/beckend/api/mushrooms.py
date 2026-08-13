from pathlib import Path

import joblib
import pandas as pd
from fastapi import APIRouter

from db.shema import MushroomData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "mushrooms_model.pkl")


@router.post("/mushrooms/predict")
async def predict(data: MushroomData):
    df = pd.DataFrame([data.dict()])
    df.columns = [c.replace("_", "-") for c in df.columns]
    df["veil-type"] = "p"

    pred = model.predict(df)
    return {"prediction": int(pred[0])}
