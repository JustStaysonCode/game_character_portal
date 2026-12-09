from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.entities import Game, Character, CharacterPhrase
from app.domain.ports import GameRepository, CharacterRepository
from app.infrastructure.db.models import GameModel, CharacterModel, CharacterPhraseModel

def _game_to_domain(m: GameModel) -> Game:
    return Game(id=m.id, slug=m.slug, name=m.name, created_at=m.created_at)


def _char_to_domain(m: CharacterModel) -> Character:
    return Character(
        id=m.id,
        game_id=m.game_id,
        slug=m.slug,
        name=m.name,
        title=m.title,
        image_url=m.image_url,
        created_at=m.created_at,
    )

def _phrase_to_domain(m: CharacterPhraseModel) -> CharacterPhrase:
    return CharacterPhrase(
        id=m.id,
        character_id=m.character_id,
        title=m.title,
        text=m.text,
        order=m.order,
    )

class SqlGameRepository(GameRepository):
    def __init__(self, session: Session):
        self.session = session

    def get_by_slug(self, slug: str) -> Optional[Game]:
        row = self.session.scalar(select(GameModel).where(GameModel.slug == slug))
        return _game_to_domain(row) if row else None

    def list_all(self) -> list[Game]:
        rows = self.session.scalars(select(GameModel).order_by(GameModel.id)).all()
        return [_game_to_domain(r) for r in rows]


class SqlCharacterRepository(CharacterRepository):
    def __init__(self, session: Session):
        self.session = session

    def list_by_game(self, game_id: int) -> list[Character]:
        rows = self.session.scalars(
            select(CharacterModel).where(CharacterModel.game_id == game_id)
            .order_by(CharacterModel.id)
        ).all()
        return [_char_to_domain(r) for r in rows]

    def get_by_game_and_slug(self, game_id: int, slug: str) -> Optional[Character]:
        row = self.session.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_id,
            CharacterModel.slug == slug,
        ))
        return _char_to_domain(row) if row else None

    def get_by_slug(self, slug: str) -> Optional[Character]:
        row = self.session.scalar(select(CharacterModel).where(
            CharacterModel.slug == slug,
        ))
        return _char_to_domain(row) if row else None

    def list_phrases(self, character_id: int) -> list[CharacterPhrase]:
        rows = self.session.scalars(
            select(CharacterPhraseModel)
            .where(CharacterPhraseModel.character_id == character_id)
            .order_by(CharacterPhraseModel.order)
        ).all()
        return [_phrase_to_domain(r) for r in rows]