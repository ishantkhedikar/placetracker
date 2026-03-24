from fastapi import FastAPI
from app.auth.api import router as auth_router

app = FastAPI(title="PlaceTrackr API")

app.include_router(auth_router, prefix="/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"message": "PlaceTrackr API Running"}