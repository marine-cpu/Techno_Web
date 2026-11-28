from fastapi import FastAPI

app = FastAPI(title="Racing Service")

@app.get("/")
def home() -> dict:
    return {"message": "Welcome to Racing Service API"}

@app.get("/health")
def health() -> dict:
    return {"message": "Racing Service API is healthy"}