uvicorn app.main:app --reload

cd C:\Users\Robot\PycharmProjects\game_character_portal\frontend
python -m http.server 5500

пересоздать всё вручную + залить сид
python -c "from app.infrastructure.db.session import Base, engine; from app.infrastructure.db import models; Base.metadata.drop_all(engine); Base.metadata.create_all(engine); print('reset')"
python -m scripts.seed