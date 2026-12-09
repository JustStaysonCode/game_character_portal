from app.domain.exceptions import NotFound
from app.domain.ports import CharacterRepository


class GetCharacterDetail:
    def __init__(self, repo: CharacterRepository):
        self.repo = repo

    def execute(self, slug: str):
        character = self.repo.get_by_slug(slug)
        if not character:
            raise NotFound("Character", "slug", slug)

        phrases = self.repo.list_phrases(character.id)
        return character, phrases