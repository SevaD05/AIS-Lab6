from fastapi import FastAPI

from app.routers.phrases import router as phrases_router

app = FastAPI(
    title="Idiomix Dictionary API",
    description="English-Russian idiom dictionary with usage examples",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Idiomix Dictionary API"
    }


app.include_router(phrases_router)