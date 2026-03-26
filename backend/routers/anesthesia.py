from fastapi import APIRouter

router = APIRouter(prefix="/anesthesia")

@router.get("/ibw")
def ibw(height:float, gender:str):
    if gender == "male":
        w = 50 + 0.9*(height-152)
    else:
        w = 45.5 + 0.9*(height-152)
    return {"IBW": round(w,2)}
