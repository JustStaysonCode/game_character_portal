from sqlalchemy import select

from app.infrastructure.db.session import SessionLocal
from app.infrastructure.db import models  # noqa: F401
from app.infrastructure.db.models import (
    GameModel, CharacterModel, CharacterPhraseModel,
)


GAMES = [
    {"slug": "dota", "name": "Dota 2"},
    {"slug": "deadlock", "name": "Deadlock"},
]

CHARACTERS = {
    "dota": [
        {"slug": "pudge", "name": "Pudge", "title": "Мясник с Поля Битвы",
         "image_url": "/images/characters/pudge.png"},
        {"slug": "mirana", "name": "Mirana", "title": "Принцесса Луны",
         "image_url": "/images/characters/mirana.png"},
        {"slug": "hoodwink", "name": "Hoodwink", "title": "Лесная Плутовка",
         "image_url": "/images/characters/hoodwink.png"},
    ],
    "deadlock": [
        {"slug": "abrams", "name": "Abrams", "title": "The Detective",
         "image_url": "/images/characters/abrams.png"},
        {"slug": "infernus", "name": "Infernus", "title": "Поджигатель",
         "image_url": "/images/characters/infernus.png"},
        {"slug": "bebop", "name": "Bebop", "title": "Тягач",
         "image_url": "/images/characters/bebop.png"},
    ],
}

# ===== Реплики: тексты синхронизированы с HTML-карточками =====

PUDGE_PHRASES = [
    {"title": "Убийство врага",
     "text": "«Хм-м, попробуй жизнь на вкус!»"},
    {"title": "Смерть",
     "text": "«Порежьте меня на кусочки, я бы сделал для вас то же самое.»"},
    {"title": "Возрождение",
     "text": "«Я как шаверма - если не повезло, будешь страдать.»"},
]

MIRANA_PHRASES = [
    {"title": "Убийство врага",
     "text": "«Что, вскружила я тебе голову?»"},
    {"title": "Смерть",
     "text": "«Звёзды, примите меня!»"},
    {"title": "Редкие фразы",
     "text": "«Звёзды встали как надо, победа будет за нами.»"},
]

HOODWINK_PHRASES = [
    {"title": "Снаряжение",
     "text": "«Don't even think about it, I can drop the lot of you before you can spit.»"},
    {"title": "Появление",
     "text": "«Ehhh, there's some nice woodland around here. Guess I could be bothered.»"},
    {"title": "Насмешка",
     "text": "«There's a lot of more we could do with a bag if you ask me. Which no one ever does. Because why on earth would they? We're not exactly talking about geniuses are we? Honestly, there's a real lack of imagination around here.»"},
]

INFERNUS_PHRASES = [
    {"title": "Выбор и отмена героя",
     "text": "«What'll it be today?» / «Believe me, I've seen some things.» / «They don't need a bouncer when I'm tending bar!» / «Let's go complete a ritual.»"},
    {"title": "Способности (Napalm)",
     "text": "«Someone order a cocktail?!» / «Light 'em up!» / «Settin' the spark!»"},
    {"title": "Убийства и серии",
     "text": "«Sorry, pal.» / «There's a reason they don't need a bouncer when I'm tendin' bar.» / «Anyone else wanna play with fire?»"},
]

BEBOP_PHRASES = [
    {"title": "Select",
     "text": "«People get me all wrong. I'm not interested in violence for violence's sake! I'm interested in violence for money's sake.»"},
    {"title": "Kill Enemy Hero",
     "text": "«Gettin' close to me was never gonna work out well for ya.»"},
    {"title": "Situational",
     "text": "«Nice try!»"},
]


def seed():
    db = SessionLocal()
    try:
        # ===== 1. ИГРЫ =====
        game_map = {}
        for g in GAMES:
            row = db.scalar(select(GameModel).where(GameModel.slug == g["slug"]))
            if not row:
                row = GameModel(slug=g["slug"], name=g["name"])
                db.add(row)
                db.flush()
                print(f"  + игра: {row.name} (id={row.id})")
            else:
                print(f"  • игра уже есть: {row.name}")
            game_map[g["slug"]] = row.id  # ← сохраняем ID, не объект

        # ===== 2. ПЕРСОНАЖИ =====
        for game_slug, chars in CHARACTERS.items():
            game_id = game_map[game_slug]
            for c in chars:
                row = db.scalar(select(CharacterModel).where(
                    CharacterModel.game_id == game_id,
                    CharacterModel.slug == c["slug"],
                ))
                if not row:
                    row = CharacterModel(
                        game_id=game_id,
                        slug=c["slug"],
                        name=c["name"],
                        title=c["title"],
                        image_url=c["image_url"],
                    )
                    db.add(row)
                    db.flush()
                    print(f"  + персонаж: {row.name} ({game_slug})")
                else:
                    print(f"  • персонаж уже есть: {row.name} ({game_slug})")

        # ===== 3. РЕПЛИКИ PUDGE =====
        pudge = db.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_map["dota"],
            CharacterModel.slug == "pudge",
        ))
        if pudge:
            existing = db.scalars(select(CharacterPhraseModel).where(
                CharacterPhraseModel.character_id == pudge.id
            )).all()
            if not existing:
                for i, p in enumerate(PUDGE_PHRASES):
                    db.add(CharacterPhraseModel(
                        character_id=pudge.id,
                        title=p["title"],
                        text=p["text"],
                        order=i,
                    ))
                print(f"  + реплики Pudge: {len(PUDGE_PHRASES)}")
            else:
                print(f"  • реплики Pudge уже есть: {len(existing)}")

        # ===== 4. РЕПЛИКИ MIRANA =====
        mirana = db.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_map["dota"],
            CharacterModel.slug == "mirana",
        ))
        if mirana:
            existing = db.scalars(select(CharacterPhraseModel).where(
                CharacterPhraseModel.character_id == mirana.id
            )).all()
            if not existing:
                for i, p in enumerate(MIRANA_PHRASES):
                    db.add(CharacterPhraseModel(
                        character_id=mirana.id,
                        title=p["title"],
                        text=p["text"],
                        order=i,
                    ))
                print(f"  + реплики Mirana: {len(MIRANA_PHRASES)}")
            else:
                print(f"  • реплики Mirana уже есть: {len(existing)}")

        # ===== 4.1. РЕПЛИКИ HOODWINK =====
        hoodwink = db.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_map["dota"],
            CharacterModel.slug == "hoodwink",
        ))
        if hoodwink:
            existing = db.scalars(select(CharacterPhraseModel).where(
                CharacterPhraseModel.character_id == hoodwink.id
            )).all()
            if not existing:
                for i, p in enumerate(HOODWINK_PHRASES):
                    db.add(CharacterPhraseModel(
                        character_id=hoodwink.id,
                        title=p["title"],
                        text=p["text"],
                        order=i,
                    ))
                print(f"  + реплики Hoodwink: {len(HOODWINK_PHRASES)}")
            else:
                print(f"  • реплики Hoodwink уже есть: {len(existing)}")

        # ===== 4.2. РЕПЛИКИ INFERNUS =====
        infernus = db.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_map["deadlock"],
            CharacterModel.slug == "infernus",
        ))
        if infernus:
            existing = db.scalars(select(CharacterPhraseModel).where(
                CharacterPhraseModel.character_id == infernus.id
            )).all()
            if not existing:
                for i, p in enumerate(INFERNUS_PHRASES):
                    db.add(CharacterPhraseModel(
                        character_id=infernus.id,
                        title=p["title"],
                        text=p["text"],
                        order=i,
                    ))
                print(f"  + реплики Infernus: {len(INFERNUS_PHRASES)}")
            else:
                print(f"  • реплики Infernus уже есть: {len(existing)}")

        # ===== 4.3. РЕПЛИКИ BEBOP =====
        bebop = db.scalar(select(CharacterModel).where(
            CharacterModel.game_id == game_map["deadlock"],
            CharacterModel.slug == "bebop",
        ))
        if bebop:
            existing = db.scalars(select(CharacterPhraseModel).where(
                CharacterPhraseModel.character_id == bebop.id
            )).all()
            if not existing:
                for i, p in enumerate(BEBOP_PHRASES):
                    db.add(CharacterPhraseModel(
                        character_id=bebop.id,
                        title=p["title"],
                        text=p["text"],
                        order=i,
                    ))
                print(f"  + реплики Bebop: {len(BEBOP_PHRASES)}")
            else:
                print(f"  • реплики Bebop уже есть: {len(existing)}")

        # ===== 5. КОММИТ — в самом конце =====
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    print("Запуск сида...")
    seed()
    print("Готово.")