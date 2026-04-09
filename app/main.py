from fastapi import FastAPI
from app.api.routes import analyze
from app.models import segmentation
from app.api.routes import recommend


app = FastAPI(title="Cloth Analyzer API")

app.include_router(analyze.router, prefix="/api/v1")
app.include_router(recommend.router, prefix="/api/v1")
@app.get("/")
def root():
    return {"message": "Closet API is running 🚀"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.on_event("startup")
def load_models():
    # forces model load once
    _ = segmentation.model