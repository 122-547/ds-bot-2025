
import aiosqlite

import logging
from typing import Optional, List
import aiohttp
# from config import Config
# import asyncio
from yandex_music import ClientAsync
import re

logger = logging.getLogger(__name__)


class Settings:
    def __init__(self, pool_size: int = 5):
        self._pool_size = pool_size
        self._pool = []
        self._in_use: Optional[aiosqlite.Connection] = None
        logger.info("Загружен класс настроек")

    async def init(self,):
        await self._pool_init()
        await self._api_init()

    async def _pool_init(self,):
        try:
            for i in range(self._pool_size):
                conn = await aiosqlite.connect("database.db")
                self._pool.append(conn)
            logger.info("Инициализация пула подключений завершена удачно")
        except Exception as e:
            logger.error(f"Ошибка инициализации пула подключений: {e}")

    async def _api_init(self,):
        try:
            self._client = ClientAsync()
            await self._client.init()
            logger.info("API Я.Музыки инициализирован успешно")
        except Exception as e:
            logger.error(f"Ошибка инициализации API Я.Музыки: {e}")

    def get_connection(self,) -> aiosqlite.Connection:
        try:
            conn = self._pool.pop()
            self._in_use = conn
            logger.info("Подключение выдано удачно")
            return conn
        except Exception as e:
            logger.error(f"Ошибка выдачи подключения: {e}")

    def release_connection(self, conn: aiosqlite.Connection):
        try:
            self._pool.append(conn)
            self._in_use = None
            logger.info("Подключени было возвращено удачно")
        except Exception as e:
            logger.error(f"Ошибка возвтрата подключения: {e}")

    async def get_data(self, ids: List[int], user_id: int):
        try:
            result = []
            tracks = await self._client.tracks(ids)
            for track  in tracks:
                track_id: int = track.id
                track_name = track.title
                authors = track.artists
                track_data = {
                    "id": track_id,
                    "title": track_name,
                    "authors": authors,
                }
                result.append(track_data)
            return result
            
        except Exception as e:
            logger.error(f"Ошибка получения данных от API Я.Музыки: {e}")

    @staticmethod
    async def is_url(url: str) -> bool:
        try:

            pattern = r'https?://music\.yandex\.(ru|com)/album/\d+/track/\d+'
            if re.match(pattern, url):
                return True

            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    return response.status == 200
        except:
            return False

    # async def send_response(self, response):
    #     try:
    #         while responses:
    #             ...

    #         logger.info(f"({len(responses)}) запросов к API Я.Музыки отправлено успешно")
    #     except Exception as e:
    #         logger.error(f"Ошибка отправки ({len(responses)}) запросов к API Я.Музыки: {e}")
    @staticmethod
    def get_id(url: str) -> Optional[int]:
        try:
            return int(url.split("track/")[1].split("?")[0])
        except Exception as e:
            logger.error(f"Ошибка извлечения id из ссылки: {e}")
            return None

    
    async def check_track(self, id) -> bool:
        try:
            conn = self.get_connection()
            async with conn.execute("SELECT * FROM users WHERE id=?", (id,)) as cursor:
                result = await cursor.fetchall()
            if result:
                return True
            else:
                return False
        except Exception as e:
            logger.error(f"Ошибка проверки наличия трека в дб")
        finally:
            self.release_connection(conn)
        
    async def check_ban(self, id) -> bool:
        try:
            conn = self.get_connection()
            async with conn.execute("SELECT * FROM users WHERE votes LIKE ?", (f"%{id}%")) as cursor:
                result = await cursor.fetchall()

            if len(result) < 3:
                return False
            else:
                return True
            
        except Exception as e:
            logger.error(f"Ошибка проверки бана пользователя: {e}")
        
        finally:
            self.release_connection(conn)
    
    async def update_tracks(self, exist: bool, track: dict, user_id) -> bool:
        try:
            conn = self.get_connection()
            track_id = track["id"]
            authors = ", ".join(track["authors"])
            track_name = track["title"]

            
            if exist:
                votes = await conn.execute("SELECT votes FROM users WHERE id=?", (track_id,))
                votes = votes.fetchall()[0][0]
                async with conn.execute("UPDATE users SET votes = votes || ? WHERE id=?", (f" {user_id}", track_id)):
                    await conn.commit()
                    logger.info(f"Добавлен голос пользователя {user_id} за трек {track_id}")
                    return True
            else:
                async with conn.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (track_id, track_name, authors, str(user_id))) as cursor:
                    await conn.commit()
                    logger.info(f"Добавлен новый трек {track_id} пользователем {user_id}")
                    return True

        except Exception as e:
            logger.error(f"Ошибка добавления трека в дб: {e}")
            return False
        
        finally:
            self.release_connection(conn)