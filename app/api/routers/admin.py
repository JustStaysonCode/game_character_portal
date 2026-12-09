from fastapi import APIRouter

from app.infrastructure.db.session import Base, engine
from app.infrastructure.db import models  # noqa: F401

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.post("/create-tables")
def create_tables():
    Base.metadata.create_all(bind=engine)
    return {"message": "Tables created"}


@router.post("/drop-tables")
def drop_tables():
    Base.metadata.drop_all(bind=engine)
    return {"message": "Tables dropped"}


@router.post("/reset-db")
def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    return {"message": "Database reset"}