from app.domain.entities import Game, Character
from app.domain.exceptions import NotFound
from app.domain.ports import GameRepository, CharacterRepository


class ListGames:
    def __init__(self, game_repo: GameRepository):
        self.game_repo = game_repo

    def execute(self) -> list[Game]:
        return self.game_repo.list_all()


class ListCharactersOfGame:
    def __init__(self, game_repo: GameRepository, character_repo: CharacterRepository):
        self.game_repo = game_repo
        self.character_repo = character_repo

    def execute(self, game_slug: str) -> tuple[Game, list[Character]]:
        game = self.game_repo.get_by_slug(game_slug)
        if not game:
            raise NotFound("game", "slug", game_slug)
        return game, self.character_repo.list_by_game(game.id)