import uvicorn
from fastapi import FastAPI

from api import student, bank, diabet, mushrooms, telecom, titanic, phone

app = FastAPI(title="ML All Models")

app.include_router(student.router, tags=["StudentPerformance"])
app.include_router(bank.router, tags=["Bank"])
app.include_router(diabet.router, tags=["Diabetes"])
app.include_router(mushrooms.router, tags=["Mushrooms"])
app.include_router(telecom.router, tags=["Telecom"])
app.include_router(titanic.router, tags=["Titanic"])
app.include_router(phone.router, tags=["Phone"])

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
