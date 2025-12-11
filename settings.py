# # import aiosqlite
# # import logging
# # from typing import Optional, List
# # import aiohttp
# # # from config import Config
# # # import asyncio
# # from yandex_music import ClientAsync
# # import re
# # import asyncio

# # logger = logging.getLogger(__name__)


# # class Settings:
# #     def __init__(self, pool_size: int = 5):
# #         self._pool_size = pool_size
# #         self._pool = []
# #         self._in_use: Optional[aiosqlite.Connection] = None
# #         self._api: Optional[ClientAsync] = None

# #         logger.info("Загружен класс настроек")

# #     async def init(self,):
# #         await asyncio.gather(self._api_init(), self._pool_init())

# #     async def _pool_init(self,):
# #         try:
# #             for i in range(self._pool_size):
# #                 conn = await aiosqlite.connect("database.db")
# #                 self._pool.append(conn)
# #             logger.info("Инициализация пула подключений завершена удачно")
# #         except Exception as e:
# #             logger.error(f"Ошибка инициализации пула подключений: {e}")

# #     async def _api_init(self,):
# #         try:
# #             self._client = ClientAsync()
# #             self._api = await self._client.init()
            
                
# #             logger.info("API Я.Музыки инициализирован успешно")

# #         except Exception as e:
# #             logger.error(f"Ошибка инициализации API Я.Музыки: {e}")

# #     def release_connection(self, conn: aiosqlite.Connection):
# #         try:
# #             self._pool.append(conn)
# #             self._in_use = None
# #             logger.info("Подключение возвращено успешно")
# #         except Exception as e:
# #             logger.error(f"Ошибка возвтрата подключения: {e}")

# #     async def get_connection(self,) -> Optional[aiosqlite.Connection]:
# #         time = 0
# #         try:
# #             if not self._pool:
# #                 while not self._pool and time < 3:
# #                     time += 0.1
# #                     await asyncio.sleep(0.1)
# #                 logger.info("Все подключения заняты")
# #                 return None
            
# #             conn = self._pool.pop()
# #             self._in_use = conn
# #             logger.info("Подключение выдано успешно")
# #             return conn
            
# #         except Exception as e:
# #             logger.error(f"Ошибка выдачи подключения: {e}")

    
# #     async def get_api(self,) -> Optional[ClientAsync]:
# #         try:
# #             return self._api
            
# #         except Exception as e:
# #             logger.error(f"Ошибка получения API: {e}")

 

# #     async def get_data(self, ids: List[int], user_id: int):
# #         api = await self.get_api()
# #         try:
# #             result = []
# #             tracks = await api.tracks(ids)
# #             for track  in tracks:
# #                 track_id: int = track.id
# #                 track_name = track.title
# #                 authors = track.artists
# #                 track_data = {
# #                     "id": track_id,
# #                     "title": track_name,
# #                     "authors": authors,
# #                 }
# #                 result.append(track_data)
# #             logger.info("Данные получены и сгруппированы успешно")
# #             return result
            
# #         except Exception as e:
# #             logger.error(f"Ошибка получения данных от API Я.Музыки: {e}")


# #     @staticmethod
# #     async def is_url(url: str) -> bool:
# #         try:

# #             pattern = r'https?://music\.yandex\.(ru|com)/track/\d+'
# #             if re.match(pattern, url):
# #                 return True

# #             async with aiohttp.ClientSession() as session:
# #                 async with session.get(url) as response:
# #                     return response.status == 200
# #             logger.info("Ссылка проверена успешно")
# #         except Exception as e:
# #             logger.error(f"Ошибка проверки ссылки: {e}")
# #             return False
        

# #     async def create_user(self, id: int):
# #         try:
# #             conn = await self.get_connection()
# #             await conn.execute("INSERT INTO users (id) VALUES (?)", (id,))
# #             await conn.commit()
# #             logger.info(f"Пользователь {id} успешно добавлен в дб")
# #         except Exception as e:
# #             logger.error(f"Ошибка создания нового пользователя: {e}")
        
# #         finally:
# #             self.release_connection(conn)
  
# #     @staticmethod
# #     def get_id(url: str) -> Optional[int]:
# #         try:
# #             result = int(url.split("track/")[1].split("?")[0])
# #             logger.info("ID извлечен успешно")
# #             return result 
# #         except Exception as e:
# #             logger.error(f"Ошибка извлечения id из ссылки: {e}")
# #             return None

    
# #     async def check_track(self, id) -> bool:
# #         try:
# #             conn = await self.get_connection()
# #             async with conn.execute("SELECT id FROM tracks WHERE id=?", (id,)) as cursor:
# #                 result = await cursor.fetchall()
# #             if result:
# #                 logger.info("Результат проверки трека показал результат: трек существует")
# #                 return True
# #             else:
# #                 logger.info("Результат проверки трека показал результат: трека не существует")
# #                 return False
# #         except Exception as e:
# #             logger.error(f"Ошибка проверки наличия трека в дб")
# #         finally:
# #             self.release_connection(conn)

# #     async def check_member(self, id) -> bool:
# #         try:
# #             conn = await self.get_connection()
# #             async with conn.execute("SELECT id FROM users WHERE id=?", (id,)) as cursor:
# #                 result = await cursor.fetchall()
# #                 if result:
# #                     logger.info("Результат провреки пользователя показал результат: пользователь существует")
# #                     return True
# #                 else:
# #                     logger.info("Результат провреки пользователя показал результат: пользователя не существует")
# #                     return False
# #         except Exception as e:
# #             logger.error(f"Ошибка проверки наличия пользователя в дб: {e}")
        
# #         finally:
# #             self.release_connection(conn)

# #     async def check_ban(self, id) -> bool:
# #         try:
# #             conn = await self.get_connection()
# #             async with conn.execute("SELECT tracks FROM users WHERE id=?", (id,)) as cursor:
# #                 result = await cursor.fetchall() # [*] or [ ]
# #                 if result[0][0] is not None:

# #                     count = len(result[0][0].split())
# #                     if count < 3:
# #                         logger.info("Результат проверки бана пользователя показал результат: пользователь не в бане")
# #                         return False
# #                     else:
# #                         logger.info("Результат проверки бана пользователя показал результат: пользователь в бане")
# #                         return True
# #                 else:
# #                     logger.info("Результат проверки бана пользователя показал результат: пользователь не в бане")
# #                     return False

# #         except Exception as e:
# #             logger.error(f"Ошибка проверки бана пользователя: {e}")

# #         finally:
# #             self.release_connection(conn)

# #     async def update_tracks(self, exist: bool, track: dict, user_id: int) -> bool:
# #         try: 
# #             logger.info("Трек добавляется...")
# #             conn = await self.get_connection()
# #             track_id = track["id"]
# #             authors = ", ".join([artist.name for artist in track["authors"]])
# #             track_name = track["title"]
# #             user_tracks = await conn.execute("SELECT tracks FROM users WHERE id=?", (user_id,))
# #             user_tracks = await user_tracks.fetchall()
# #             logger.info("Данные извлечены успешно")
# #             if user_tracks[0][0] is not None:
# #                 user_tracks = user_tracks[0][0].split()
# #                 user_tracks.append(track_id)
# #                 user_tracks = " ".join(user_tracks)
# #             else:
# #                 user_tracks = str(track_id)

# #             await conn.execute("UPDATE users SET tracks=? WHERE id=?", (user_tracks, user_id))
# #             await conn.commit()
# #             logging.info("Данные пользователя обновлены успешно")



# #             if exist:
# #                 votes = await conn.execute("SELECT votes FROM tracks WHERE id=?", (track_id,))
# #                 votes = await votes.fetchall()
# #                 votes = votes[0][0]
# #                 await conn.execute("UPDATE tracks SET votes=? WHERE id=?", (votes+1, track_id))
                
# #                 await conn.commit()
                
# #             else:
# #                 await conn.execute("INSERT INTO tracks (id, name, authors, votes) VALUES (?, ?, ?, ?)", (int(track_id), track_name, authors, 1))
# #                 await conn.commit()
# #             logging.info("Данные трека обновлены успешно")
# #             return True
            
        
# #         except Exception as e:
# #             logger.error(f"Ошибка добавления трека в дб: {e}")
# #             return False
# #         finally:
# #             self.release_connection(conn)


# #     async def get_all_tracks(self,):
# #         try:
# #             conn = await self.get_connection()
# #             result = await conn.execute("SELECT * FROM tracks")
# #             result = await result.fetchall()
# #             data = {}
# #             for i in result:
# #                 data.update({
# #                     "id": i[0],
# #                     "title": i[1],
# #                     "authors": i[2],
# #                     "votes": i[3]
# #                 })
# #             return data
# #         except Exception as e:
# #             logger.error(f"Ошибка выдачи всех треков из дб: {e}")

# #         finally:
# #             self.release_connection(conn)

# #     @staticmethod
# #     def create_track_list(tracks: dict):
# #         track_list = []
        
# #         l = len(tracks)
# #         ll = 20 # длина одной страницы
# #         parts = (l + ll )// ll
# #         start = 0
        
# #         for part in range(parts):
# #             data = []
# #             num = 0
# #             for track in tracks[start:start+ll]: # 1. name - authors
# #                 num += 1
# #                 data.append(f"{num}. {track['title']} - {track['authors']}")

# #             start += ll
# #             track_list.append(data)
# #         return track_list
        
# #     async def get_my_votes(self, id: int):
# #         try:
# #             conn = await self.get_connection()
# #             result = await conn.execute("SELECT tracks FROM users WHERE id=?", (id,))
# #             result = await result.fetchall()
# #             result = result[0][0]
# #             votes = [int(id_) for id_ in result.split()]
# #             vote_tracks = []
# #             for vote in votes:
# #                 result = await conn.execute("SELECT name, authors FROM tracks WHERE id=?", (vote,))
# #                 result = await result.fetchall()
# #                 if [result[0][0], result[0][1]] not in vote_tracks:
# #                     vote_tracks.append([result[0][0], result[0][1]])

# #             return vote_tracks
# #         except Exception as e:
# #             logger.error(f"Ошибка получения голосов пользователя {id}: {e}")

# #         finally:
# #             self.release_connection(conn)

# #     # async def

# import aiosqlite
# import logging
# from typing import Optional, List, Dict, Any
# import aiohttp
# from yandex_music import ClientAsync, Track
# import re
# import asyncio
# from contextlib import asynccontextmanager

# logger = logging.getLogger(__name__)


# class Settings:
#     def __init__(self, pool_size: int = 5):
#         self._pool_size = pool_size
#         self._pool = []
#         self._client: Optional[ClientAsync] = None
#         self._database_path = "database.db"
        
#         logger.info("Загружен класс настроек")

#     async def init(self):
#         """Инициализация пула подключений и API"""
#         await asyncio.gather(self._api_init(), self._pool_init())

#     async def _pool_init(self):
#         """Инициализация пула подключений к БД"""
#         try:
#             # Создаем таблицы при первом запуске
#             conn = await aiosqlite.connect(self._database_path)
#             await self._create_tables(conn)
#             await conn.close()
            
#             # Создаем пул подключений
#             for i in range(self._pool_size):
#                 conn = await aiosqlite.connect(self._database_path)
#                 self._pool.append(conn)
                
#             logger.info(f"Инициализация пула подключений ({self._pool_size}) завершена успешно")
#         except Exception as e:
#             logger.error(f"Ошибка инициализации пула подключений: {e}")
#             raise

#     async def _create_tables(self, conn: aiosqlite.Connection):
#         """Создание таблиц в БД"""
#         try:
#             await conn.execute("""
#                 CREATE TABLE IF NOT EXISTS users (
#                     id INTEGER PRIMARY KEY,
#                     tracks TEXT,
#                     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#                 )
#             """)
            
#             await conn.execute("""
#                 CREATE TABLE IF NOT EXISTS tracks (
#                     id INTEGER PRIMARY KEY,
#                     name TEXT NOT NULL,
#                     authors TEXT NOT NULL,
#                     votes INTEGER DEFAULT 0,
#                     added_by INTEGER,
#                     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#                     FOREIGN KEY (added_by) REFERENCES users(id)
#                 )
#             """)
            
#             await conn.commit()
#             logger.info("Таблицы в БД созданы/проверены")
#         except Exception as e:
#             logger.error(f"Ошибка создания таблиц: {e}")
#             raise

#     async def _api_init(self):
#         """Инициализация API Яндекс.Музыки"""
#         try:
#             self._client = ClientAsync()
#             await self._client.init()
#             logger.info("API Яндекс.Музыки инициализирован успешно")
#         except Exception as e:
#             logger.error(f"Ошибка инициализации API Яндекс.Музыки: {e}")
#             raise

#     @asynccontextmanager
#     async def _get_connection_context(self):
#         """Контекстный менеджер для работы с подключениями"""
#         conn = None
#         try:
#             conn = await self.get_connection()
#             yield conn
#         finally:
#             if conn:
#                 self.release_connection(conn)

#     def release_connection(self, conn: aiosqlite.Connection):
#         """Возврат подключения в пул"""
#         try:
#             if conn not in self._pool:
#                 self._pool.append(conn)
#             logger.debug("Подключение возвращено в пул")
#         except Exception as e:
#             logger.error(f"Ошибка возврата подключения: {e}")

#     async def get_connection(self) -> Optional[aiosqlite.Connection]:
#         """Получение подключения из пула"""
#         try:
#             max_attempts = 30  # 3 секунды максимум
#             for attempt in range(max_attempts):
#                 if self._pool:
#                     conn = self._pool.pop()
#                     logger.debug("Подключение выдано успешно")
#                     return conn
#                 await asyncio.sleep(0.1)
                
#             logger.warning("Все подключения заняты, превышено время ожидания")
#             return None
#         except Exception as e:
#             logger.error(f"Ошибка выдачи подключения: {e}")
#             return None

#     async def get_api(self) -> Optional[ClientAsync]:
#         """Получение API клиента"""
#         try:
#             if not self._client:
#                 await self._api_init()
#             return self._client
#         except Exception as e:
#             logger.error(f"Ошибка получения API: {e}")
#             return None

#     async def get_data(self, ids: List[int], user_id: int) -> List[Dict[str, Any]]:
#         """Получение данных о треках от API"""
#         api = await self.get_api()
#         if not api:
#             logger.error("API не доступен")
#             return []
            
#         try:
#             result = []
#             tracks: List[Track] = await api.tracks(ids)
            
#             for track in tracks:
#                 if not track:
#                     continue
                    
#                 track_data = {
#                     "id": track.id,
#                     "title": track.title,
#                     "authors": ", ".join([artist.name for artist in track.artists]) if track.artists else "Неизвестный исполнитель",
#                 }
#                 result.append(track_data)
                
#             logger.info(f"Данные для {len(ids)} треков получены успешно")
#             return result
            
#         except Exception as e:
#             logger.error(f"Ошибка получения данных от API Яндекс.Музыки: {e}")
#             return []

#     @staticmethod
#     async def is_url(url: str) -> bool:
#         """Проверка является ли строка ссылкой на Яндекс.Музыку"""
#         try:
#             pattern = r'https?://music\.yandex\.(ru|com)/album/\d+/track/\d+'
#             if re.match(pattern, url):
#                 return True
            
#             pattern2 = r'https?://music\.yandex\.(ru|com)/track/\d+'
#             if re.match(pattern2, url):
#                 return True
                
#             logger.info("Ссылка проверена успешно")
#             return False
#         except Exception as e:
#             logger.error(f"Ошибка проверки ссылки: {e}")
#             return False

#     async def create_user(self, user_id: int) -> bool:
#         """Создание нового пользователя"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return False
                
#             try:
#                 await conn.execute(
#                     "INSERT OR IGNORE INTO users (id) VALUES (?)", 
#                     (user_id,)
#                 )
#                 await conn.commit()
#                 logger.info(f"Пользователь {user_id} успешно добавлен в БД")
#                 return True
#             except Exception as e:
#                 logger.error(f"Ошибка создания нового пользователя {user_id}: {e}")
#                 return False

#     @staticmethod
#     def get_id(url: str) -> Optional[int]:
#         """Извлечение ID трека из ссылки"""
#         try:
#             # Обрабатываем разные форматы ссылок
#             patterns = [
#                 r'music\.yandex\.(?:ru|com)/album/\d+/track/(\d+)',
#                 r'music\.yandex\.(?:ru|com)/track/(\d+)',
#                 r'track/(\d+)'
#             ]
            
#             for pattern in patterns:
#                 match = re.search(pattern, url)
#                 if match:
#                     track_id = int(match.group(1))
#                     logger.info(f"ID {track_id} извлечен успешно из URL")
#                     return track_id
            
#             logger.warning(f"Не удалось извлечь ID из ссылки: {url}")
#             return None
#         except (ValueError, IndexError, AttributeError) as e:
#             logger.error(f"Ошибка извлечения ID из ссылки {url}: {e}")
#             return None

#     async def check_track(self, track_id: int) -> bool:
#         """Проверка существования трека в БД"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return False
                
#             try:
#                 async with conn.execute(
#                     "SELECT 1 FROM tracks WHERE id = ?", 
#                     (track_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
#                     exists = result is not None
                    
#                     logger.info(f"Трек {track_id} существует: {exists}")
#                     return exists
#             except Exception as e:
#                 logger.error(f"Ошибка проверки наличия трека {track_id} в БД: {e}")
#                 return False

#     async def check_member(self, user_id: int) -> bool:
#         """Проверка существования пользователя в БД"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return False
                
#             try:
#                 async with conn.execute(
#                     "SELECT 1 FROM users WHERE id = ?", 
#                     (user_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
#                     exists = result is not None
                    
#                     logger.info(f"Пользователь {user_id} существует: {exists}")
#                     return exists
#             except Exception as e:
#                 logger.error(f"Ошибка проверки наличия пользователя {user_id} в БД: {e}")
#                 return False

#     async def check_ban(self, user_id: int) -> bool:
#         """Проверка превышения лимита треков пользователем"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return True  # Безопасный вариант
                
#             try:
#                 async with conn.execute(
#                     "SELECT tracks FROM users WHERE id = ?", 
#                     (user_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
                    
#                     if result and result[0]:
#                         track_ids = result[0].strip()
#                         if track_ids:
#                             count = len(track_ids.split())
#                             is_banned = count >= 3  # Лимит 3 трека
#                             logger.info(f"Пользователь {user_id} в бане: {is_banned} (треков: {count})")
#                             return is_banned
                    
#                     logger.info(f"Пользователь {user_id} не в бане")
#                     return False
                    
#             except Exception as e:
#                 logger.error(f"Ошибка проверки бана пользователя {user_id}: {e}")
#                 return True  # Безопасный вариант

#     async def update_tracks(self, exist: bool, track: Dict[str, Any], user_id: int) -> bool:
#         """Обновление треков в БД"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return False
                
#             try:
#                 track_id = int(track["id"])
#                 track_name = str(track["title"])
#                 authors = str(track["authors"])
                
#                 # Получаем текущие треки пользователя
#                 async with conn.execute(
#                     "SELECT tracks FROM users WHERE id = ?", 
#                     (user_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
#                     current_tracks = result[0] if result and result[0] else ""
                
#                 # Добавляем новый трек
#                 track_ids = current_tracks.split() if current_tracks else []
#                 if str(track_id) not in track_ids:
#                     track_ids.append(str(track_id))
#                     new_tracks = " ".join(track_ids)
                    
#                     await conn.execute(
#                         "UPDATE users SET tracks = ? WHERE id = ?",
#                         (new_tracks, user_id)
#                     )
#                     logger.info(f"Треки пользователя {user_id} обновлены")
                
#                 # Обновляем или добавляем трек в таблицу tracks
#                 if exist:
#                     await conn.execute(
#                         "UPDATE tracks SET votes = votes + 1 WHERE id = ?",
#                         (track_id,)
#                     )
#                     logger.info(f"Голос за трек {track_id} добавлен")
#                 else:
#                     await conn.execute(
#                         """INSERT INTO tracks 
#                            (id, name, authors, votes, added_by) 
#                            VALUES (?, ?, ?, 1, ?)""",
#                         (track_id, track_name, authors, user_id)
#                     )
#                     logger.info(f"Трек {track_id} добавлен в БД")
                
#                 await conn.commit()
#                 return True
                
#             except Exception as e:
#                 logger.error(f"Ошибка добавления трека в БД: {e}")
#                 await conn.rollback()
#                 return False

#     async def get_all_tracks(self) -> List[Dict[str, Any]]:
#         """Получение всех треков из БД"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return []
                
#             try:
#                 async with conn.execute(
#                     "SELECT id, name, authors, votes FROM tracks ORDER BY votes DESC"
#                 ) as cursor:
#                     rows = await cursor.fetchall()
                    
#                     result = []
#                     for row in rows:
#                         track_data = {
#                             "id": row[0],
#                             "title": row[1],
#                             "authors": row[2],
#                             "votes": row[3]
#                         }
#                         result.append(track_data)
                    
#                     logger.info(f"Получено {len(result)} треков из БД")
#                     return result
                    
#             except Exception as e:
#                 logger.error(f"Ошибка получения треков из БД: {e}")
#                 return []

#     @staticmethod
#     def create_track_list(tracks: List[Dict[str, Any]], page_size: int = 20) -> List[List[str]]:
#         """Создание списка треков для пагинации"""
#         try:
#             if not tracks:
#                 return []
                
#             pages = []
            
#             for i in range(0, len(tracks), page_size):
#                 page_tracks = tracks[i:i + page_size]
#                 page_data = []
                
#                 for j, track in enumerate(page_tracks, 1):
#                     track_num = i + j
#                     page_data.append(f"{track_num}. {track['title']} - {track['authors']}")
                
#                 pages.append(page_data)
            
#             logger.info(f"Создано {len(pages)} страниц с треками")
#             return pages
#         except Exception as e:
#             logger.error(f"Ошибка создания списка треков: {e}")
#             return []

#     async def get_my_votes(self, user_id: int) -> List[str]:
#         """Получение треков, за которые проголосовал пользователь"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return []
                
#             try:
#                 # Получаем ID треков пользователя
#                 async with conn.execute(
#                     "SELECT tracks FROM users WHERE id = ?", 
#                     (user_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
                    
#                     if not result or not result[0]:
#                         logger.info(f"У пользователя {user_id} нет голосов")
#                         return []
                    
#                     track_ids = result[0].strip().split()
#                     if not track_ids:
#                         return []
                
#                 # Получаем информацию о треках
#                 vote_tracks = []
#                 placeholders = ','.join('?' for _ in track_ids)
                
#                 async with conn.execute(
#                     f"SELECT name, authors FROM tracks WHERE id IN ({placeholders})",
#                     track_ids
#                 ) as cursor:
#                     rows = await cursor.fetchall()
                    
#                     for i, (name, authors) in enumerate(rows, 1):
#                         vote_tracks.append(f"{i}. {name} - {authors}")
                
#                 logger.info(f"Получено {len(vote_tracks)} треков пользователя {user_id}")
#                 return vote_tracks
                
#             except Exception as e:
#                 logger.error(f"Ошибка получения голосов пользователя {user_id}: {e}")
#                 return []

#     async def add_vote(self, user_id: int, track_id: int) -> bool:
#         """Добавление голоса пользователя за трек"""
#         async with self._get_connection_context() as conn:
#             if not conn:
#                 return False
                
#             try:
#                 # Проверяем, не голосовал ли уже пользователь за этот трек
#                 async with conn.execute(
#                     "SELECT tracks FROM users WHERE id = ?", 
#                     (user_id,)
#                 ) as cursor:
#                     result = await cursor.fetchone()
                    
#                     if result and result[0]:
#                         track_ids = result[0].split()
#                         if str(track_id) in track_ids:
#                             logger.warning(f"Пользователь {user_id} уже голосовал за трек {track_id}")
#                             return False
                
#                 # Добавляем голос
#                 await conn.execute(
#                     "UPDATE tracks SET votes = votes + 1 WHERE id = ?",
#                     (track_id,)
#                 )
                
#                 # Обновляем треки пользователя
#                 if result and result[0]:
#                     new_tracks = f"{result[0]} {track_id}"
#                 else:
#                     new_tracks = str(track_id)
                    
#                 await conn.execute(
#                     "UPDATE users SET tracks = ? WHERE id = ?",
#                     (new_tracks.strip(), user_id)
#                 )
                
#                 await conn.commit()
#                 logger.info(f"Голос пользователя {user_id} за трек {track_id} добавлен")
#                 return True
                
#             except Exception as e:
#                 logger.error(f"Ошибка добавления голоса: {e}")
#                 await conn.rollback()
#                 return False

#     async def close(self):
#         """Корректное закрытие всех подключений"""
#         try:
#             for conn in self._pool:
#                 await conn.close()
#             self._pool.clear()
            
#             if self._client:
#                 await self._client.close()
                
#             logger.info("Все подключения закрыты")
#         except Exception as e:
#             logger.error(f"Ошибка при закрытии подключений: {e}")

# settings.py
# settings.py
import aiosqlite
import logging
import re
from typing import List, Dict, Any, Optional
from contextlib import asynccontextmanager

from config import Config

# Опциональный импорт Yandex.Music
try:
    from yandex_music import ClientAsync
    YM_AVAILABLE = True
except:
    ClientAsync = None
    YM_AVAILABLE = False

logger = logging.getLogger(__name__)


class Settings:
    def __init__(self):
        self.db_path = Config.DATABASE_PATH
        self._client: Optional[ClientAsync] = None

    async def init(self):
        """Создание таблиц + запуск API ЯМ."""
        async with self._get_conn() as conn:
            await self._create_tables(conn)

        if YM_AVAILABLE:
            try:
                self._client = ClientAsync()
                await self._client.init()
                logger.info("Yandex.Music API initialized")
            except Exception as e:
                logger.error(f"YM API init failed: {e}")
                self._client = None
        else:
            logger.info("yandex_music package not installed")

    @asynccontextmanager
    async def _get_conn(self):
        conn = await aiosqlite.connect(self.db_path)
        conn.row_factory = aiosqlite.Row
        try:
            yield conn
        finally:
            await conn.close()

    async def _create_tables(self, conn):
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                tracks TEXT
            )
        """)
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS tracks (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                authors TEXT NOT NULL,
                votes INTEGER DEFAULT 0,
                added_by INTEGER
            )
        """)
        await conn.commit()

    # ------------------------- DB HELPERS -----------------------------

    async def create_user(self, user_id: int):
        async with self._get_conn() as conn:
            await conn.execute("INSERT OR IGNORE INTO users (id, tracks) VALUES (?, ?)", (user_id, ""))
            await conn.commit()

    async def check_member(self, user_id: int) -> bool:
        async with self._get_conn() as conn:
            cur = await conn.execute("SELECT 1 FROM users WHERE id=?", (user_id,))
            return bool(await cur.fetchone())

    async def check_ban(self, user_id: int) -> bool:
        async with self._get_conn() as conn:
            cur = await conn.execute("SELECT tracks FROM users WHERE id=?", (user_id,))
            row = await cur.fetchone()
            if not row or not row["tracks"]:
                return False
            return len(row["tracks"].split()) >= Config.MAX_TRACKS_PER_USER

    async def check_track(self, track_id: int) -> bool:
        async with self._get_conn() as conn:
            cur = await conn.execute("SELECT 1 FROM tracks WHERE id=?", (track_id,))
            return bool(await cur.fetchone())

    async def update_tracks(self, exist: bool, track: Dict[str, Any], user_id: int):
        track_id = int(track["id"])

        async with self._get_conn() as conn:
            # обновляем пользователя
            cur = await conn.execute("SELECT tracks FROM users WHERE id=?", (user_id,))
            row = await cur.fetchone()
            now = row["tracks"].split() if row and row["tracks"] else []

            if str(track_id) not in now:
                now.append(str(track_id))

            await conn.execute("UPDATE users SET tracks=? WHERE id=?", (" ".join(now), user_id))

            # обновляем / добавляем трек
            if exist:
                await conn.execute("UPDATE tracks SET votes=votes+1 WHERE id=?", (track_id,))
            else:
                await conn.execute(
                    "INSERT INTO tracks(id, name, authors, votes, added_by) VALUES(?,?,?,?,?)",
                    (track_id, track["title"], track["authors"], 1, user_id)
                )

            await conn.commit()

    async def get_all_tracks(self) -> List[Dict[str, Any]]:
        async with self._get_conn() as conn:
            cur = await conn.execute("SELECT id, name, authors, votes FROM tracks ORDER BY votes DESC")
            rows = await cur.fetchall()
            return [
                {"id": r["id"], "title": r["name"], "authors": r["authors"], "votes": r["votes"]}
                for r in rows
            ]

    async def get_my_votes(self, user_id: int) -> List[str]:
        async with self._get_conn() as conn:
            cur = await conn.execute("SELECT tracks FROM users WHERE id=?", (user_id,))
            row = await cur.fetchone()
            if not row or not row["tracks"]:
                return []

            ids = row["tracks"].split()
            placeholders = ",".join("?" for _ in ids)

            cur2 = await conn.execute(f"SELECT name, authors FROM tracks WHERE id IN ({placeholders})", ids)
            rows = await cur2.fetchall()
            return [f"{i+1}. {r['name']} - {r['authors']}" for i, r in enumerate(rows)]

    # ------------------------- YANDEX MUSIC -----------------------------

    async def get_data(self, ids: List[int]) -> List[Dict[str, Any]]:
        if not self._client:
            return []

        try:
            tracks = await self._client.tracks(ids)
            out = []
            for t in tracks:
                if not t:
                    continue
                authors = ", ".join(a.name for a in t.artists) if t.artists else "Неизвестный"
                out.append({"id": t.id, "title": t.title, "authors": authors})
            return out
        except Exception as e:
            logger.error(f"YM data error: {e}")
            return []

    # ------------------------- UTILS -----------------------------

    @staticmethod
    def extract_id(url: str) -> Optional[int]:
        p = r"(?:track/)(\d+)"
        m = re.search(p, url)
        return int(m.group(1)) if m else None
