# from dotenv import load_dotenv
# import os
# import logging

# load_dotenv()

# class Config:
#     TOKEN = os.getenv("TOKEN")
#     ADMIN_ID = os.getenv("ADMIN_ID")
        


# config.py
# class Config:
#     TOKEN = os.getenv("TOKEN")
#     ADMIN_ID = 1829653229  # ID администратора для пересылки сообщений
#     VOTE_LIMIT = 5  # Лимит голосов на пользователя
# config.py
# config.py
# config.py
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    TOKEN: str = os.getenv("TOKEN", "").strip()
    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "database.db")
    ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0"))
    MAX_TRACKS_PER_USER: int = int(os.getenv("MAX_TRACKS_PER_USER", "3"))
    YANDEX_MUSIC_TOKEN: str = os.getenv("YANDEX_MUSIC_TOKEN", "").strip()


if not Config.TOKEN:
    raise RuntimeError("ERROR: TOKEN not provided in .env")
