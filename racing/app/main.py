from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import horses

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield

app = FastAPI(title="Racing Service", lifespan=lifespan)

app.include_router(horses.router)

@app.get("/")
def home() -> dict[str,str]:
    return {"message": "Welcome to Racing Service API"}

@app.get("/health")
def health() -> dict[str,str]:
    return {"message": "Racing Service API is healthy"}