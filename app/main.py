from fastapi import FastAPI

app = FastAPI(title="Food AI Platform")

@app.get("/")
def home():
    return {
        "message": "Food AI Platform Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }