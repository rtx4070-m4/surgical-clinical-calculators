from fastapi import APIRouter

router = APIRouter(prefix="/surgery")

@router.get("/asa")
def asa(score:int):
    return {"ASA": score}

@router.get("/surgical_apgar")
def surgical_apgar(ebl:int, hr:int, map:int):
    score = 10 - (ebl/1000) + (hr/40) + (map/40)
    return {"surgical_apgar": score}
