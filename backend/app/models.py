from pydantic import BaseModel


class HoroscopeRequest(BaseModel):
    name: str
    dob: str          # YYYY-MM-DD
    time: str         # HH:MM
    latitude: float
    longitude: float
    timezone: str


class HoroscopeResponse(BaseModel):
    status: str
    message: str