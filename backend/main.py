from fastapi import FastAPI

app = FastAPI(
    title="DhiVrittiAI",
    description="Our own AI platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "DhiVrittiAI",
        "message": "Welcome to DhiVrittiAI!",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
