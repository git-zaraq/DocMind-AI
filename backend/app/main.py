from fastapi import FastAPI

from app.api.upload import router as upload_router

app = FastAPI(
    title="DocMind AI",
    version="1.0.0",
    description="AI-powered PDF Chat Assistant"
)

app.include_router(upload_router)


@app.get("/")
def root():
    return {"message": "Welcome to DocMind AI 🚀"}


@app.get("/health")
def health():
    return {"status": "healthy"}