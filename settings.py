import aiosqlite
import logging
from typing import Optional, List
import aiohttp
# from config import Config
# import asyncio
from yandex_music import ClientAsync
import re
import asyncio

logger = logging.getLogger(__name__)


class Settings:
    def __init__(self, pool_size: int = 5):
        self._pool_size = pool_size
        self._pool = []
        self._in_use: Optional[aiosqlite.Connection] = None
        self._api_in_use: Optional[ClientAsync] = None
        self._api_pool = []
        logger.info("Загружен класс настроек")

    async def init(self,):
        await asyncio.gather(self._api_init(), self._pool_init())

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
            for i in range(self._pool_size):
                conn = await self._client.init()
                self._api_pool.append(conn)
            logger.info("API Я.Музыки инициализирован успешно")

        except Exception as e:
            logger.error(f"Ошибка инициализации API Я.Музыки: {e}")

    async def get_connection(self,) -> Optional[aiosqlite.Connection]:
        time = 0
        try:
            if not self._pool:
                while not self._pool and time < 3:
                    time += 0.1
                    await asyncio.sleep(0.1)
                logger.info("Все подключения заняты")
                return None
            
            conn = self._pool.pop()
            self._in_use = conn
            logger.info("Подключение выдано успешно")
            return conn
            
        except Exception as e:
            logger.error(f"Ошибка выдачи подключения: {e}")

    def release_connection(self, conn: aiosqlite.Connection):
        try:
            self._pool.append(conn)
            self._in_use = None
            logger.info("Подключение возвращено успешно")
        except Exception as e:
            logger.error(f"Ошибка возвтрата подключения: {e}")
    
    async def get_api(self,) -> Optional[ClientAsync]:
        time = 0
        try:
            if not self._api_pool:
                while not self._api_pool and time < 3:
                    time += 0.1
                    await asyncio.sleep(0.1)
                logger.info("Все API заняты")
                return None
            conn = self._api_pool.pop()
            self._api_in_use = conn
            logger.info("API выдано успешно")
            return conn
            
        except Exception as e:
            logger.error(f"Ошибка получения API: {e}")

    def release_api(self, api: ClientAsync):
        try:
            self._api_pool.append(api)
            self._api_in_use = None
            logger.info("API возвращено успешно")
        except Exception as e:
            logger.error(f"Ошибка возврата подключения к API: {e}")


    async def get_data(self, ids: List[int], user_id: int):
        api = await self.get_api()
        try:
            result = []
            tracks = await api.tracks(ids)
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
            logger.info("Данные получены и сгруппированы успешно")
            return result
            
        except Exception as e:
            logger.error(f"Ошибка получения данных от API Я.Музыки: {e}")
        finally:
            self.release_api(api)

    @staticmethod
    async def is_url(url: str) -> bool:
        try:

            pattern = r'https?://music\.yandex\.(ru|com)/track/\d+'
            if re.match(pattern, url):
                return True

            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    return response.status == 200
            logger.info("Ссылка проверена успешно")
        except Exception as e:
            logger.error(f"Ошибка проверки ссылки: {e}")
            return False
        

    async def create_user(self, id: int):
        try:
            conn = await self.get_connection()
            await conn.execute("INSERT INTO users (id) VALUES (?)", (id,))
            await conn.commit()
            logger.info(f"Пользователь {id} успешно добавлен в дб")
        except Exception as e:
            logger.error(f"Ошибка создания нового пользователя: {e}")
        
        finally:
            self.release_connection(conn)
  
    @staticmethod
    def get_id(url: str) -> Optional[int]:
        try:
            result = int(url.split("track/")[1].split("?")[0])
            logger.info("ID извлечен успешно")
            return result 
        except Exception as e:
            logger.error(f"Ошибка извлечения id из ссылки: {e}")
            return None

    
    async def check_track(self, id) -> bool:
        try:
            conn = await self.get_connection()
            async with conn.execute("SELECT id FROM tracks WHERE id=?", (id,)) as cursor:
                result = await cursor.fetchall()
            if result:
                logger.info("Результат проверки трека показал результат: трек существует")
                return True
            else:
                logger.info("Результат проверки трека показал результат: трека не существует")
                return False
        except Exception as e:
            logger.error(f"Ошибка проверки наличия трека в дб")
        finally:
            self.release_connection(conn)

    async def check_member(self, id) -> bool:
        try:
            conn = await self.get_connection()
            async with conn.execute("SELECT id FROM users WHERE id=?", (id,)) as cursor:
                result = await cursor.fetchall()
                if result:
                    logger.info("Результат провреки пользователя показал результат: пользователь существует")
                    return True
                else:
                    logger.info("Результат провреки пользователя показал результат: пользователя не существует")
                    return False
        except Exception as e:
            logger.error(f"Ошибка проверки наличия пользователя в дб: {e}")
        
        finally:
            self.release_connection(conn)

    async def check_ban(self, id) -> bool:
        try:
            conn = await self.get_connection()
            async with conn.execute("SELECT tracks FROM users WHERE id=?", (id,)) as cursor:
                result = await cursor.fetchall() # [*] or [ ]
                if result[0][0] is not None:

                    count = len(result[0][0].split())
                    if count < 3:
                        logger.info("Результат проверки бана пользователя показал результат: пользователь не в бане")
                        return False
                    else:
                        logger.info("Результат проверки бана пользователя показал результат: пользователь в бане")
                        return True
                else:
                    logger.info("Результат проверки бана пользователя показал результат: пользователь не в бане")
                    return False

        except Exception as e:
            logger.error(f"Ошибка проверки бана пользователя: {e}")

        finally:
            self.release_connection(conn)

    async def update_tracks(self, exist: bool, track: dict, user_id: int) -> bool:
        try: 
            logger.info("Трек добавляется...")
            conn = await self.get_connection()
            track_id = track["id"]
            authors = ", ".join([artist.name for artist in track["authors"]])
            track_name = track["title"]
            user_tracks = await conn.execute("SELECT tracks FROM users WHERE id=?", (user_id,))
            user_tracks = await user_tracks.fetchall()
            logger.info("Данные извлечены успешно")
            if user_tracks[0][0] is not None:
                # print(user_tracks, user_tracks[0][0])
                # user_tracks = user_tracks[0][0].split()
                # user_tracks.append(track_id)
                user_tracks = user_tracks[0][0].split()
                user_tracks.append(track_id)
                user_tracks = " ".join(user_tracks)
            else:
                user_tracks = str(track_id)

            await conn.execute("UPDATE users SET tracks=? WHERE id=?", (user_tracks, user_id))
            await conn.commit()
            logging.info("Данные пользователя обновлены успешно")



            if exist:
                votes = await conn.execute("SELECT votes FROM tracks WHERE id=?", (track_id,))
                votes = await votes.fetchall()
                votes = votes[0][0]
                await conn.execute("UPDATE tracks SET votes=? WHERE id=?", (votes+1, track_id))
                
                await conn.commit()
                
            else:
                await conn.execute("INSERT INTO tracks (id, name, authors, votes) VALUES (?, ?, ?, ?)", (int(track_id), track_name, authors, 1))
                await conn.commit()
            logging.info("Данные трека обновлены успешно")
            return True
            
        
        except Exception as e:
            logger.error(f"Ошибка добавления трека в дб: {e}")
            return False
        finally:
            self.release_connection(conn)