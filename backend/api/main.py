from fastapi import FastAPI
from backend.routers import trauma, surgery, anesthesia, orthopedics

app = FastAPI(title="SurgiCalc AI Enterprise")

app.include_router(trauma.router)
app.include_router(surgery.router)
app.include_router(anesthesia.router)
app.include_router(orthopedics.router)

@app.get("/")
def root():
    return {"status": "SurgiCalc AI running"}
