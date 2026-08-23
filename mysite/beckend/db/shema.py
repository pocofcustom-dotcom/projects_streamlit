from pydantic import BaseModel


class StudentData(BaseModel):
    gender: str
    reading_score: int
    writing_score: int
    race_ethnicity: str
    parental_level_of_education: str
    lunch: str
    test_preparation_course: str


class BankData(BaseModel):
    person_age: int
    person_income: float
    person_emp_exp: int
    loan_amnt: float
    loan_int_rate: float
    credit_score: int
    person_home_ownership: str


class DiabetData(BaseModel):
    pregnancies: int
    glucose: int
    blood_pressure: int
    skin_thickness: int
    insulin: int
    bmi: float
    diabetes_pedigree_function: float
    age: int


class MushroomData(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


class TelecomData(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


class TitanicData(BaseModel):
    pclass: int
    sex: str
    age: int
    fare: float
    embarked: str
    familySize: int


class PhoneData(BaseModel):
    Rating: float
    Num_Ratings: int
    RAM: int
    ROM: int
    Battery: int
    Processor: str
    Front_Cam: int