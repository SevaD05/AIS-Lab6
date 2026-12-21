from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.phrases import router as phrases_router

app = FastAPI(
    title="Idiomix Dictionary API",
    description="English-Russian idiom dictionary with usage examples",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8090",
        "http://localhost:5173",
        "https://sevad05.github.io",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Idiomix Dictionary API"
    }


app.include_router(phrases_router)