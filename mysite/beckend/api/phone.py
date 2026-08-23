from pathlib import Path

import joblib
import pandas as pd
from fastapi import APIRouter

from db.shema import PhoneData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "phone_model.pkl")
scaler = joblib.load(MODELS / "phone_scaler.pkl")
le = joblib.load(MODELS / "phone_label_encoder.pkl")


@router.post("/phone/predict")
async def predict(data: PhoneData):
    proc_enc = le.transform([data.Processor])[0] if data.Processor in le.classes_ else -1
    X = pd.DataFrame([[data.Rating, data.Num_Ratings, data.RAM, data.ROM,
                        data.Battery, proc_enc, data.Front_Cam]],
                      columns=["Rating", "Num_Ratings", "RAM", "ROM", "Battery", "Processor_enc", "Front_Cam"])
    X_scaled = scaler.transform(X)
    pred = model.predict(X_scaled)[0]
    return {"prediction": round(float(pred))}
