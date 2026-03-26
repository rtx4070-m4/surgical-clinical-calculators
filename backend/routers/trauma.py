from fastapi import APIRouter

router = APIRouter(prefix="/trauma")

@router.get("/gcs")
def gcs(eye:int, verbal:int, motor:int):
    return {"GCS": eye + verbal + motor}

@router.get("/shock_index")
def shock_index(hr:int, sbp:int):
    return {"shock_index": hr / sbp}
