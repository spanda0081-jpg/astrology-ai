from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="Astrology AI API",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Astrology AI Backend Running"
    }