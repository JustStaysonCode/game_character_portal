from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.api.schemas import CharacterDetailOut, PhraseOut
from app.application.use_cases.characters import GetCharacterDetail
from app.domain.exceptions import NotFound
from app.infrastructure.repositories.sql_character_repository import SqlCharacterRepository

router = APIRouter(prefix="/api/characters", tags=["characters"])


@router.get("/{slug}", response_model=CharacterDetailOut)
def get_character_detail(slug: str, db: Session = Depends(get_db)):
    repo = SqlCharacterRepository(db)
    uc = GetCharacterDetail(repo)
    try:
        character, phrases = uc.execute(slug)
    except NotFound:
        raise HTTPException(status_code=404, detail="Character not found")

    return CharacterDetailOut(
        id=character.id,
        game_id=character.game_id,
        slug=character.slug,
        name=character.name,
        title=character.title,
        image_url=character.image_url,
        phrases=[
            PhraseOut(id=p.id, title=p.title, text=p.text, order=p.order)
            for p in phrases
        ],
    )