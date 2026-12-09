from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.api.schemas import (
    CharacterListOut, CharacterShortOut, GameOut,
)
from app.application.use_cases.games import ListCharactersOfGame, ListGames
from app.domain.exceptions import NotFound
from app.infrastructure.repositories.sql_character_repository import (
    SqlCharacterRepository, SqlGameRepository,
)

router = APIRouter(prefix="/api", tags=["games"])


def _list_games_uc(db: Session = Depends(get_db)) -> ListGames:
    return ListGames(game_repo=SqlGameRepository(db))


def _list_chars_uc(db: Session = Depends(get_db)) -> ListCharactersOfGame:
    return ListCharactersOfGame(
        game_repo=SqlGameRepository(db),
        character_repo=SqlCharacterRepository(db),
    )


@router.get("/games", response_model=list[GameOut])
def list_games(uc: ListGames = Depends(_list_games_uc)):
    """Список всех игр (Dota 2, Deadlock)."""
    games = uc.execute()
    return [GameOut(id=g.id, slug=g.slug, name=g.name) for g in games]


@router.get("/games/{slug}/characters", response_model=CharacterListOut)
def list_characters_of_game(slug: str, uc: ListCharactersOfGame = Depends(_list_chars_uc)):
    """Список персонажей выбранной игры."""
    try:
        game, chars = uc.execute(slug)
    except NotFound:
        raise HTTPException(404, f"Игра '{slug}' не найдена")

    return CharacterListOut(
        game=GameOut(id=game.id, slug=game.slug, name=game.name),
        characters=[
            CharacterShortOut(
                id=c.id, slug=c.slug, name=c.name,
                title=c.title, image_url=c.image_url,
            )
            for c in chars
        ],
    )