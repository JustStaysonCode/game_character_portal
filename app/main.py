from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers import admin, auth, characters, games
from app.infrastructure.db.session import Base, engine
from app.infrastructure.db import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Game Character Portal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok"}


app.include_router(auth.router)
app.include_router(admin.router)
app.include_router(games.router)
app.include_router(characters.router)