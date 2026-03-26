from fastapi import APIRouter

router = APIRouter(prefix="/orthopedics")

@router.get("/bmi")
def bmi(weight:float, height_cm:float):
    h = height_cm / 100
    return {"BMI": weight / (h*h)}
