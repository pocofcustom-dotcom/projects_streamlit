import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.title("ML All Models")

model = st.selectbox("chose one model:", [
    "StudentPerformance", "Bank", "Diabetes", "Mushrooms", "Telecom", "Titanic", "Phone",
])


def send(url: str, payload: dict):
    try:
        r = requests.post(f"{API}{url}", json=payload, timeout=5)
        st.code(r.json() if r.status_code == 200 else r.text)
    except requests.exceptions.ConnectionError:
        st.error("Бэкенд не запущен (uvicorn main:app --reload на порту 8000)")


if model == "StudentPerformance":
    gender = st.selectbox("gender", ["male", "female"])
    reading_score = st.number_input("reading score", 0, 100, 0)
    writing_score = st.number_input("writing score", 0, 100, 0)
    race_ethnicity = st.selectbox("race ethnicity", ["group A", "group B", "group C", "group D", "group E"])
    parental = st.selectbox("parental level_of education",
                             ["some high school", "high school", "some college",
                              "associate's degree", "bachelor's degree", "master's degree"])
    lunch = st.selectbox("lunch", ["standard", "free/reduced"])
    test_course = st.selectbox("test preparation course", ["none", "completed"])

    if st.button("check"):
        send("/student/predict", {
            "gender": gender,
            "reading_score": reading_score,
            "writing_score": writing_score,
            "race_ethnicity": race_ethnicity,
            "parental_level_of_education": parental,
            "lunch": lunch,
            "test_preparation_course": test_course,
        })

elif model == "Bank":
    person_age = st.number_input("person age", 18, 100, 25)
    person_income = st.number_input("person income", 0.0, value=50000.0)
    person_emp_exp = st.number_input("person emp exp", 0, 50, 3)
    loan_amnt = st.number_input("loan amnt", 0.0, value=10000.0)
    loan_int_rate = st.number_input("loan int rate", 0.0, 100.0, 11.5)
    credit_score = st.number_input("credit score", 300, 850, 650)
    person_home_ownership = st.selectbox("person home ownership", ["MORTGAGE", "RENT", "OWN", "OTHER"])

    if st.button("check"):
        send("/bank/predict", {
            "person_age": person_age,
            "person_income": person_income,
            "person_emp_exp": person_emp_exp,
            "loan_amnt": loan_amnt,
            "loan_int_rate": loan_int_rate,
            "credit_score": credit_score,
            "person_home_ownership": person_home_ownership,
        })

elif model == "Diabetes":
    pregnancies = st.number_input("pregnancies", 0, 20, 0)
    glucose = st.number_input("glucose", 0, 300, 0)
    blood_pressure = st.number_input("blood pressure", 0, 200, 0)
    skin_thickness = st.number_input("skin thickness", 0, 100, 0)
    insulin = st.number_input("insulin", 0, 900, 0)
    bmi = st.number_input("bmi", 0.0, value=0.0)
    dpf = st.number_input("diabetes pedigree function", 0.0, value=0.0)
    age = st.number_input("age", 0, 120, 0)

    if st.button("check"):
        send("/diabet/predict", {
            "pregnancies": pregnancies,
            "glucose": glucose,
            "blood_pressure": blood_pressure,
            "skin_thickness": skin_thickness,
            "insulin": insulin,
            "bmi": bmi,
            "diabetes_pedigree_function": dpf,
            "age": age,
        })

elif model == "Mushrooms":
    fields = {
        "cap_shape": ["c", "f", "k", "s", "x"],
        "cap_surface": ["g", "s", "y"],
        "cap_color": ["c", "e", "g", "n", "p", "r", "u", "w", "y"],
        "bruises": ["t", "f"],
        "odor": ["c", "f", "l", "m", "n", "p", "s", "y"],
        "gill_attachment": ["f", "a", "d", "n"],
        "gill_spacing": ["w", "c", "d"],
        "gill_size": ["n", "b"],
        "gill_color": ["e", "g", "h", "k", "n", "o", "p", "r", "u", "w", "y"],
        "stalk_shape": ["t", "e"],
        "stalk_root": ["c", "e", "r", "b", "?", "z"],
        "stalk_surface_above_ring": ["k", "s", "y", "f"],
        "stalk_surface_below_ring": ["k", "s", "y", "f"],
        "stalk_color_above_ring": ["c", "e", "g", "n", "o", "p", "w", "y", "b"],
        "stalk_color_below_ring": ["c", "e", "g", "n", "o", "p", "w", "y", "b"],
        "veil_color": ["o", "w", "y", "n"],
        "ring_number": ["o", "t", "n"],
        "ring_type": ["f", "l", "n", "p", "e", "g", "m", "z"],
        "spore_print_color": ["h", "k", "n", "o", "r", "u", "w", "y", "b"],
        "population": ["c", "n", "s", "v", "y", "a"],
        "habitat": ["g", "l", "m", "p", "u", "w", "d"],
    }
    payload = {name: st.selectbox(name, options) for name, options in fields.items()}

    if st.button("check"):
        send("/mushrooms/predict", payload)

elif model == "Telecom":
    gender = st.selectbox("gender", ["Female", "Male"])
    senior = st.number_input("SeniorCitizen", 0, 1, 0)
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])
    tenure = st.number_input("tenure", 0, value=0)
    phone_service = st.selectbox("PhoneService", ["Yes", "No"])
    multiple_lines = st.selectbox("MultipleLines", ["No", "No phone service", "Yes"])
    internet_service = st.selectbox("InternetService", ["DSL", "Fiber optic", "No"])
    online_security = st.selectbox("OnlineSecurity", ["No", "No internet service", "Yes"])
    online_backup = st.selectbox("OnlineBackup", ["No", "No internet service", "Yes"])
    device_protection = st.selectbox("DeviceProtection", ["No", "No internet service", "Yes"])
    tech_support = st.selectbox("TechSupport", ["No", "No internet service", "Yes"])
    streaming_tv = st.selectbox("StreamingTV", ["No", "No internet service", "Yes"])
    streaming_movies = st.selectbox("StreamingMovies", ["No", "No internet service", "Yes"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("PaperlessBilling", ["Yes", "No"])
    payment_method = st.selectbox("PaymentMethod", ["Electronic check", "Mailed check",
                                                      "Bank transfer (automatic)", "Credit card (automatic)"])
    monthly_charges = st.number_input("MonthlyCharges", 0.0, format="%.2f")
    total_charges = st.number_input("TotalCharges", 0.0, format="%.2f")

    if st.button("check"):
        send("/telecom/predict", {
            "gender": gender, "SeniorCitizen": senior, "Partner": partner, "Dependents": dependents,
            "tenure": tenure, "PhoneService": phone_service, "MultipleLines": multiple_lines,
            "InternetService": internet_service, "OnlineSecurity": online_security,
            "OnlineBackup": online_backup, "DeviceProtection": device_protection,
            "TechSupport": tech_support, "StreamingTV": streaming_tv, "StreamingMovies": streaming_movies,
            "Contract": contract, "PaperlessBilling": paperless, "PaymentMethod": payment_method,
            "MonthlyCharges": monthly_charges, "TotalCharges": total_charges,
        })

elif model == "Titanic":
    pclass = st.selectbox("Pclass", [1, 2, 3])
    sex = st.selectbox("Sex", ["male", "female"])
    age = st.number_input("Age", 0, 100, 25)
    fare = st.number_input("Fare", 0.0, value=30.0)
    embarked = st.selectbox("Embarked", ["C", "Q", "S"])
    family_size = st.number_input("Family Size", 0, 20, 0)

    if st.button("check"):
        send("/titanic/predict", {
            "pclass": pclass, "sex": sex, "age": age, "fare": fare,
            "embarked": embarked, "familySize": family_size,
        })

elif model == "Phone":
    rating = st.number_input("Rating", 0.0, 5.0, 4.0)
    num_ratings = st.number_input("Num_Ratings", 0, value=0)
    ram = st.number_input("RAM", 0, value=4)
    rom = st.number_input("ROM", 0, value=64)
    battery = st.number_input("Battery", 0, value=5000)
    processor = st.text_input("Processor")
    front_cam = st.number_input("Front_Cam", 0, value=8)

    if st.button("check"):
        send("/phone/predict", {
            "Rating": rating, "Num_Ratings": num_ratings, "RAM": ram, "ROM": rom,
            "Battery": battery, "Processor": processor, "Front_Cam": front_cam,
        })
