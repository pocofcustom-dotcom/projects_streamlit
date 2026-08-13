from pathlib import Path
import joblib
from fastapi import APIRouter
from db.shema import StudentData

router = APIRouter()

MODELS = Path(__file__).resolve().parent.parent / "models"
model = joblib.load(MODELS / "student_model.pkl")
scaler = joblib.load(MODELS / "student_scaler.pkl")


@router.post("/student/predict")
async def predict(data: StudentData):
    d = data.dict()
    gender = [1 if d.pop("gender") == "female" else 0]
    race = d.pop("race_ethnicity")
    race_flags = [1 if race == g else 0 for g in ["group B", "group C", "group D", "group E"]]

    edu = d.pop("parental_level_of_education")
    edu_flags = [1 if edu == e else 0 for e in
                 ["bachelor's degree", "high school", "master's degree", "some college", "some high school"]]

    lunch = [1 if d.pop("lunch") == "standard" else 0]
    test_course = [1 if d.pop("test_preparation_course") == "none" else 0]
    features = gender + list(d.values()) + race_flags + edu_flags + lunch + test_course
    scaled = scaler.transform([features])
    pred = int(model.predict(scaled)[0])
    return {"prediction": pred}
