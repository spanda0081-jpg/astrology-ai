from fastapi import APIRouter
from app.models import HoroscopeRequest
from app.astrology import generate_horoscope

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/horoscope")
def horoscope(request: HoroscopeRequest):
    return generate_horoscope(request)