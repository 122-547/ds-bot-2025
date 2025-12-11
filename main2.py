# # import logging
# # from config import Config
# # from settings import Settings
# # import asyncio
# # from aiogram.fsm.storage.memory import MemoryStorage
# # from typing import Optional
# # from aiogram import Bot, Dispatcher
# # from aiogram.filters import Command
# # from aiogram.types import Message, CallbackQuery
# # from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton


# # logging.basicConfig(
# #     level=logging.INFO,
# #     format='| %(asctime)s | %(name)s | %(levelname)s | %(message)s',
# #     filename=".log",
# #     filemode="a",
# #     encoding="utf-8"
# # )

# # logger = logging.getLogger(__name__)
# # class Keyboards:
# #     def __init__(self):
# #         pass
    
# #     @staticmethod
# #     def tracks_keyboard(tracks):
# #         return ReplyKeyboardMarkup(
# #             keyboard=[
# #                 [KeyboardButton(text=f"{track['title']} - {track['authors']}")] for track in tracks
# #             ],
# #             resize_keyboard=True
# #         )

# #     @staticmethod
# #     def change_votes_keyboard():
# #         return InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton(text="Изменить", callback_data="change_tracks")]
# #             ])

# #     @staticmethod
# #     def main_menu_keyboard():
# #         return ReplyKeyboardMarkup(
# #             keyboard=[
# #                 [KeyboardButton(text="Добавать")],
# #                 [KeyboardButton(text="Голосовать")],
# #                 [KeyboardButton(text="Мои голоса")],
# #                 [KeyboardButton(text="Статистика")],
# #                 [KeyboardButton(text="Справка")],
# #                 [KeyboardButton(text="Написать админу")]
# #             ],
# #             resize_keyboard=True)
    
# #     @staticmethod
# #     def back_keyboard():
# #         return ReplyKeyboardMarkup(
# #             keyboard=[
# #                 [KeyboardButton(text="Назад")]
# #             ],
# #             resize_keyboard=True)

# #     @staticmethod
# #     def confirm_keyboard():
# #         return InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton(text="Проголосовать", callback_data="accept_vote")]
# #             ])
    
# #     @staticmethod
# #     def scroll_keyboard():
# #         return InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton("<<<", callback_data="left")],
# #                 [InlineKeyboardButton("Назад", callback_data="back")],
# #                 [InlineKeyboardButton(">>>", callback_data="right")]
# #             ])
    
# #     @staticmethod
# #     def lb_scroll_keyboard():
# #         return InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton("=X=")],
# #                 [InlineKeyboardButton("Назад", callback_data="back")],
# #                 [InlineKeyboardButton(">>>", callback_data="right")]
# #             ])
    
# #     @staticmethod
# #     def rb_scroll_keyboard():
# #         return InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton("<<<", callback_data="left")],
# #                 [InlineKeyboardButton("Назад", callback_data="back")],
# #                 [InlineKeyboardButton("=X=")]
# #             ])

# # class Methods:
# #     def __init__(self):
# #         self._storage = storage
# #         self._settings = settings
        
# #         self._keyboards = keyboards
# #         # self._tracks = await self._settings.get_all_tracks() - перенести
    
# #     async def set_zero_position(self):
# #         await self._storage.set_data("position", {0: 0})

# #     async def add_track(self, message: Message):
# #         await message.answer("Обрабатываю...")
# #         user_exist = await self._settings.check_member(message.from_user.id)
# #         if not user_exist:
# #             await self._settings.create_user(message.from_user.id)
# #         ban = await self._settings.check_ban(id=message.from_user.id)
# #         if not ban:
            
# #             url_id = self._settings.get_id(message.text)
# #             if url_id:
# #                 data = await self._settings.get_data([url_id], message.from_user.id)
# #                 if data:
# #                     check = await self._settings.check_track(id=url_id)
# #                     if check:
# #                         exist = True
# #                     else:
# #                         exist = False
                    
# #                     for track in data:
# #                         status = await self._settings.update_tracks(
# #                             exist=exist, 
# #                             track=track, 
# #                             user_id=message.from_user.id
# #                         )
                        
# #                         if status:
# #                             await message.answer("Трек принят успешно")
# #                         else: 
# #                             await message.answer("Не удалось добавить трек")
        
# #         else:
# #             await message.answer("Вы уже достигли лимита")

# #     async def add_vote(self, message: Message, track: dict):
# #         await message.answer("Обрабатываю...")
# #         user_exist = await self._settings.check_member(message.from_user.id)
# #         if not user_exist:
# #             await self._settings.create_user(message.from_user.id)
# #         ban = await self._settings.check_ban(id=message.from_user.id)
# #         if not ban:
# #                 status = await self._settings.update_tracks(exist=True, track=track, user_id=message.from_user.id)
                
# #                 if status:
# #                     await message.answer("Голос добавлен успешно")
# #                 else: 
# #                     await message.answer("Не удалось добавить голос")
# #         else:
# #             await message.answer("Вы уже достигли лимита")

# #     async def show_tracks(self, message, changes = None):
# #         position = await self._storage.get_data("position")
# #         position = position[0]
# #         _tracks = await self._settings.get_all_tracks()
# #         await self._storage.set_data("tracks", {0: _tracks})
# #         track_list = await self._settings.create_track_list(_tracks)

# #         if position == 0:
# #             keyboard = self._keyboards.lb_scroll_keyboard()
# #         elif position == len(track_list) - 1:
# #             keyboard = self._keyboards.rb_scroll_keyboard()
# #         else:
# #             keyboard = self._keyboards.scroll_keyboard()


# #         await message.answer("**СУЩЕСТВУЮЩИЕ ТРЕКИ**\n```" + "\n".join(track_list[position]) + "```", reply_markup=keyboard)
        
# #     async def show_track_info(self, message: Message):
# #         if isinstance(message.text, int):
# #             tracks = await self._storage.get_data("tracks")
# #             tracks = tracks[0]
# #             track = tracks[int(message.text)-1]
# #             result_message = None
# #             await self._storage.set_data("track", {0: track})
# #             await message.answer(result_message, reply_markup=self._keyboards.confirm_keyboard())
# #         else:
# #             await message.answer("пиши либо номер, либо выходи")

# #     async def check_stat(self, message: Message):
# #         tracks = await self._settings.get_all_tracks()
# #         track_list = []
# #         num = 0
# #         all_votes = sum([track["votes"] for track in tracks])
# #         for track in tracks:
# #             num += 1
# #             track_list.append(f"{num}. {track['title']} - {track['authors']}\t{track['votes']//all_votes*100}%")

# #         result_message = "**СТАТИСТИКА ТРЕКОВ**\n```" + "\n".join(track_list) + "```"
# #         await message.answer(result_message)


# #     async def check_my_votes(self, message: Message):
# #         my_votes = await self._settings.get_my_votes(message.from_user.id)
# #         result_message = "**ВАШИ ТРЕКИ**\n```" + "\n".join(my_votes) + "```"
# #         await message.answer(result_message) # добавить возможность что то делать с треками


# #     async def show_help(self, message: Message):
# #         await message.answer("help text")


# #     async def send_message_to_admin(self, message: Message):
# #         my_id = None
# #         await message.forward(my_id)

# #     async def change_tracks(self, message: Message = False, callback: CallbackQuery = False):
# #         if callback: 
# #             message = callback
            

# #         elif message:
# #             message = message
# #         #тут надо сделать так, что б человек как либо добавлял трек, либо через ссылку, либо через выбор, но, что б старый трек, который он замещает удалялся, в дб 2 таблицы, в users(id, tracks) нужно что б из tracks: "id1 id2 id3" убирался один id этого трека и вместо него добавлялся уже новый


# # class Handlers:
# #     def __init__(self):
# #         self._dp = dp
# #         self._methods = methods
# #         self._keyboards = keyboards
# #         self._storage = storage


# #     async def _start_handler(self, message):
# #         await self._storage.set_data("state", None)
# #         await message.answer("дарова, выбирай действие", reply_markup=self._keyboards.main_menu_keyboard())
        

# #     async def _cancel_handler(self, message: Message):
# #         await self._start_handler(message)


# #     async def _listening_callbacks(self, callback: CallbackQuery):
# #         data = callback.data
# #         position = await self._storage.get_data("position")
# #         position = position[0]
# #         if data == "left":
# #             await self._methods.show_tracks(callback, "left")
# #             await self._storage.set_data("position", {0: position-1})

# #         elif data == "accept_vote":
# #             track = await self._storage.get_data("track")
# #             track = track[0]
# #             await self._methods.vote_track(callback, track)

# #         elif data == "right":
# #             await self._methods.show_tracks(callback, "right")
# #             await self._storage.set_data("position", {0: position+1})

# #         elif data == "back":
# #             await self._start_handler(callback)

# #         elif data == "change_tracks":
# #             await self._methods.change_tracks(callback=callback)
# #             await self._storage.set_data("state", {0: "change_track"})

# #     async def _text_handler(self, message: Message):
# #         text = message.text
# #         if text == "Добавить":
# #             await self._storage.set_data("state", {0: "add_track"})

# #         elif text == "Проголосовать":
# #             await self._storage.set_data("state", {0: "vote_track"})

# #         elif text == "Мои треки":
# #             await self._methods.check_my_votes(message)

# #         elif text == "Статистика":
# #             await self._methods.check_stat(message)

# #         elif text == "Справка":
# #             await self._methods.show_help(message)

# #         elif text == "Чат с админом":
# #             await self._storage.set_data("state", {0: "chatting_admin"})
        

# #         else:
# #             state = await self._storage.get_data("state")
# #             state = state[0]
# #             if state == "add_track":
# #                 await self._methods.add_track(message)

# #             elif state == "vote_track":
# #                 await self._methods.show_track_info(message)

# #             elif state == "chatting_admin":
# #                 await self._methods.send_message_to_admin(message)
            
# #             else:
# #                 await message.answer("пиши ток по делу")


# #     async def reg_handlers(self):
# #         logger.info("начал регать хандлеры")
# #         self._dp.message.register(self._start_handler, Command("start"))
# #         self._dp.message.register(self._cancel_handler, Command("cancel"))
# #         self._dp.callback_query.register(self._listening_callbacks)
# #         self._dp.message.register(self._text_handler)
# #         logger.info("закончил регать хандлеры, успех!")

# # class MainBot:
# #     def __init__(self):
# #         self._dp = dp
# #         self._bot = bot
# #         self._handlers = handlers
# #         self._methods = methods
# #         self._settings = settings

# #     async def run(self):
# #         try:
# #             await self._methods.set_zero_position()
# #             await self._settings.init()
# #             await self._handlers.reg_handlers()
# #             await self._dp.start_polling(self._bot)
            
# #         except Exception as e:
# #             logger.error(f"Ошибка запуска бота: {e}")
# #         finally:
# #             # Закрываем сессию бота при завершении
# #             await self._bot.session.close()


# # if __name__ == "__main__":
# #     try:
# #         storage = MemoryStorage()
# #         bot = Bot(Config.TOKEN)
# #         dp = Dispatcher(storage=storage)
# #         settings = Settings()
        
# #         keyboards = Keyboards()
# #         methods = Methods()
# #         handlers = Handlers()
# #         bot = MainBot()
# #         asyncio.run(bot.run())
# #     except Exception as e:
# #         logger.error(f"Ошибка запуска классов: {e}")

# import logging
# from config import Config
# import asyncio
# from aiogram.fsm.storage.memory import MemoryStorage
# from aiogram import Bot, Dispatcher
# from aiogram.filters import Command
# from aiogram.types import Message, CallbackQuery
# from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
# from aiogram.fsm.context import FSMContext
# from aiogram.fsm.state import State, StatesGroup

# # Импортируем Settings из исправленного файла
# from settings import Settings

# # Настройка логгирования
# logging.basicConfig(
#     level=logging.INFO,
#     format='| %(asctime)s | %(name)s | %(levelname)s | %(message)s',
#     filename=".log",
#     filemode="a",
#     encoding="utf-8"
# )

# logger = logging.getLogger(__name__)

# # Определяем состояния FSM
# class UserStates(StatesGroup):
#     add_track = State()
#     vote_track = State()
#     chatting_admin = State()
#     change_track = State()

# class Keyboards:
#     def __init__(self):
#         pass
    
#     @staticmethod
#     def tracks_keyboard(tracks):
#         """Клавиатура с треками"""
#         return ReplyKeyboardMarkup(
#             keyboard=[
#                 [KeyboardButton(text=f"{track['title']} - {track['authors']}")] for track in tracks
#             ],
#             resize_keyboard=True,
#             one_time_keyboard=True
#         )

#     @staticmethod
#     def change_votes_keyboard():
#         """Клавиатура для изменения голосов"""
#         return InlineKeyboardMarkup(
#             inline_keyboard=[
#                 [InlineKeyboardButton(text="Изменить", callback_data="change_tracks")]
#             ])

#     @staticmethod
#     def main_menu_keyboard():
#         """Главное меню"""
#         return ReplyKeyboardMarkup(
#             keyboard=[
#                 [KeyboardButton(text="Добавить")],
#                 [KeyboardButton(text="Голосовать")],
#                 [KeyboardButton(text="Мои голоса")],
#                 [KeyboardButton(text="Статистика")],
#                 [KeyboardButton(text="Справка")],
#                 [KeyboardButton(text="Написать админу")]
#             ],
#             resize_keyboard=True,
#             input_field_placeholder="Выберите действие"
#         )
    
#     @staticmethod
#     def back_keyboard():
#         """Кнопка Назад"""
#         return ReplyKeyboardMarkup(
#             keyboard=[
#                 [KeyboardButton(text="Назад")]
#             ],
#             resize_keyboard=True
#         )

#     @staticmethod
#     def confirm_keyboard():
#         """Клавиатура подтверждения"""
#         return InlineKeyboardMarkup(
#             inline_keyboard=[
#                 [InlineKeyboardButton(text="Проголосовать", callback_data="accept_vote")]
#             ])
    
#     @staticmethod
#     def scroll_keyboard(left_enabled=True, right_enabled=True):
#         """Универсальная клавиатура для навигации"""
#         buttons = []
        
#         if left_enabled:
#             buttons.append(InlineKeyboardButton(text="<<<", callback_data="left"))
#         else:
#             buttons.append(InlineKeyboardButton(text="=X=", callback_data="no_action"))
            
#         buttons.append(InlineKeyboardButton(text="Назад", callback_data="back"))
        
#         if right_enabled:
#             buttons.append(InlineKeyboardButton(text=">>>", callback_data="right"))
#         else:
#             buttons.append(InlineKeyboardButton(text="=X=", callback_data="no_action"))
            
#         return InlineKeyboardMarkup(inline_keyboard=[buttons])

# class Methods:
#     def __init__(self, settings, keyboards):
#         self._settings = settings
#         self._keyboards = keyboards
#         self._tracks_cache = None
        
#     async def _update_tracks_cache(self):
#         """Обновление кэша треков"""
#         self._tracks_cache = await self._settings.get_all_tracks()
#         return self._tracks_cache
    
#     async def get_tracks(self, force_update=False):
#         """Получение треков с кэшированием"""
#         if force_update or self._tracks_cache is None:
#             await self._update_tracks_cache()
#         return self._tracks_cache
    
#     async def set_zero_position(self, state: FSMContext, user_id: int):
#         """Сброс позиции навигации"""
#         await state.update_data(position=0)
#         logger.debug(f"Сброшена позиция для пользователя {user_id}")
    
#     async def add_track(self, message: Message, state: FSMContext):
#         """Добавление нового трека"""
#         await message.answer("Обрабатываю...")
        
#         user_id = message.from_user.id
#         user_exist = await self._settings.check_member(user_id)
#         if not user_exist:
#             await self._settings.create_user(user_id)
            
#         ban = await self._settings.check_ban(user_id)
#         if ban:
#             await message.answer("Вы уже достигли лимита добавления треков")
#             await state.clear()
#             return
        
#         url_id = self._settings.get_id(message.text)
#         if not url_id:
#             await message.answer("Не удалось распознать ссылку на трек")
#             return
            
#         data = await self._settings.get_data([url_id], user_id)
#         if not data:
#             await message.answer("Не удалось получить информацию о треке")
#             return
        
#         check = await self._settings.check_track(url_id)
#         exist = bool(check)
        
#         results = []
#         for track in data:
#             status = await self._settings.update_tracks(
#                 exist=exist, 
#                 track=track, 
#                 user_id=user_id
#             )
#             results.append(status)
        
#         if any(results):
#             await message.answer("✅ Трек принят успешно")
#             await self._update_tracks_cache()
#             await state.clear()
#         else:
#             await message.answer("❌ Не удалось добавить трек")
    
#     async def add_vote(self, message: Message, track: dict, state: FSMContext):
#         """Добавление голоса за трек"""
#         await message.answer("Обрабатываю...")
        
#         user_id = message.from_user.id
#         user_exist = await self._settings.check_member(user_id)
#         if not user_exist:
#             await self._settings.create_user(user_id)
            
#         ban = await self._settings.check_ban(user_id)
#         if ban:
#             await message.answer("Вы уже достигли лимита голосов")
#             await state.clear()
#             return
            
#         status = await self._settings.update_tracks(
#             exist=True, 
#             track=track, 
#             user_id=user_id
#         )
        
#         if status:
#             await message.answer("✅ Голос добавлен успешно")
#             await self._update_tracks_cache()
#             await state.clear()
#         else:
#             await message.answer("❌ Не удалось добавить голос")
    
#     async def show_tracks(self, message_or_callback, state: FSMContext, direction=None):
#         """Показать список треков с навигацией"""
#         if isinstance(message_or_callback, CallbackQuery):
#             message = message_or_callback.message
#             user_id = message_or_callback.from_user.id
#         else:
#             message = message_or_callback
#             user_id = message.from_user.id
        
#         data = await state.get_data()
#         position = data.get("position", 0)
        
#         if direction == "left":
#             position = max(0, position - 1)
#         elif direction == "right":
#             tracks = await self.get_tracks()
#             track_list = self._settings.create_track_list(tracks)
#             position = min(len(track_list) - 1, position + 1)
        
#         await state.update_data(position=position)
        
#         tracks = await self.get_tracks()
#         track_list = self._settings.create_track_list(tracks)
        
#         if not track_list:
#             await message.answer("Пока нет треков для голосования")
#             return
        
#         # Проверяем границы
#         total_pages = len(track_list)
#         left_enabled = position > 0
#         right_enabled = position < total_pages - 1
        
#         keyboard = self._keyboards.scroll_keyboard(
#             left_enabled=left_enabled, 
#             right_enabled=right_enabled
#         )
        
#         current_page = track_list[position]
#         header = f"**СУЩЕСТВУЮЩИЕ ТРЕКИ**\nСтраница {position + 1}/{total_pages}\n"
        
#         # Форматируем с нумерацией
#         formatted_tracks = []
#         for i, track in enumerate(current_page, 1):
#             formatted_tracks.append(f"{i}. {track}")
        
#         result_message = header + "```" + "\n".join(formatted_tracks) + "```"
        
#         if isinstance(message_or_callback, CallbackQuery):
#             await message.edit_text(result_message, reply_markup=keyboard)
#         else:
#             await message.answer(result_message, reply_markup=keyboard)
    
#     async def show_track_info(self, message: Message, state: FSMContext):
#         """Показать информацию о конкретном треке"""
#         try:
#             # Пытаемся получить номер трека
#             track_num = int(message.text.strip())
#             tracks = await self.get_tracks()
            
#             if 1 <= track_num <= len(tracks):
#                 track = tracks[track_num - 1]
#                 await state.update_data(selected_track=track)
                
#                 result_message = (
#                     f"**Информация о треке**\n\n"
#                     f"🎵 **Название:** {track['title']}\n"
#                     f"👤 **Автор:** {track['authors']}\n"
#                     f"👍 **Голосов:** {track.get('votes', 0)}\n\n"
#                     f"Хотите проголосовать за этот трек?"
#                 )
                
#                 await message.answer(result_message, reply_markup=self._keyboards.confirm_keyboard())
#                 await state.set_state(UserStates.vote_track)
#             else:
#                 await message.answer("⚠️ Трек с таким номером не найден")
#         except ValueError:
#             await message.answer("⚠️ Пожалуйста, введите номер трека (например: 1, 2, 3...)")
    
#     async def check_stat(self, message: Message):
#         """Показать статистику треков"""
#         tracks = await self.get_tracks()
        
#         if not tracks:
#             await message.answer("Пока нет статистики")
#             return
        
#         track_list = []
#         all_votes = sum([track.get("votes", 0) for track in tracks])
        
#         # Сортируем по количеству голосов
#         sorted_tracks = sorted(tracks, key=lambda x: x.get("votes", 0), reverse=True)
        
#         for num, track in enumerate(sorted_tracks, 1):
#             votes = track.get("votes", 0)
#             percentage = (votes / all_votes * 100) if all_votes > 0 else 0
#             track_list.append(f"{num}. {track['title']} - {track['authors']}\t{votes} голосов ({percentage:.1f}%)")
        
#         result_message = "**СТАТИСТИКА ТРЕКОВ**\n```" + "\n".join(track_list) + "```"
#         await message.answer(result_message)
    
#     async def check_my_votes(self, message: Message):
#         """Показать треки пользователя"""
#         my_votes = await self._settings.get_my_votes(message.from_user.id)
        
#         if not my_votes:
#             await message.answer("Вы еще не голосовали за треки")
#             return
            
#         result_message = "**ВАШИ ТРЕКИ**\n```" + "\n".join(my_votes) + "```"
#         await message.answer(result_message)
    
#     async def show_help(self, message: Message):
#         """Показать справку"""
#         help_text = (
#             "🎵 **Музыкальный бот для дискотеки**\n\n"
#             "📌 **Доступные команды:**\n"
#             "/start - Главное меню\n"
#             "/cancel - Отмена текущего действия\n\n"
#             "📌 **Как пользоваться:**\n"
#             "1. **Добавить** - предложить новый трек\n"
#             "2. **Голосовать** - проголосовать за существующие треки\n"
#             "3. **Мои голоса** - посмотреть свои голоса\n"
#             "4. **Статистика** - общая статистика\n"
#             "5. **Написать админу** - связаться с администратором\n\n"
#             "💡 **Подсказка:** Отправьте ссылку на трек из Яндекс.Музыки чтобы добавить его"
#         )
#         await message.answer(help_text)
    
#     async def send_message_to_admin(self, message: Message, state: FSMContext):
#         """Переслать сообщение администратору"""
#         admin_id = Config.ADMIN_ID if hasattr(Config, 'ADMIN_ID') else None
        
#         if not admin_id:
#             logger.warning("ADMIN_ID не настроен в конфиге")
#             await message.answer("Администратор пока недоступен")
#             await state.clear()
#             return
            
#         try:
#             await message.forward(admin_id)
#             await message.answer("✅ Сообщение отправлено администратору")
#             await state.clear()
#         except Exception as e:
#             logger.error(f"Ошибка при пересылке сообщения админу: {e}")
#             await message.answer("❌ Не удалось отправить сообщение")
    
#     async def vote_track(self, callback: CallbackQuery, state: FSMContext):
#         """Проголосовать за трек"""
#         try:
#             user_id = callback.from_user.id
#             data = await state.get_data()
#             track = data.get("selected_track")
            
#             if not track:
#                 await callback.answer("Трек не выбран")
#                 return
                
#             success = await self._settings.add_vote(user_id, track['id'])
            
#             if success:
#                 await callback.answer("✅ Ваш голос учтен!")
#                 await callback.message.edit_text(
#                     f"Вы проголосовали за:\n🎵 **{track['title']}** - {track['authors']}"
#                 )
#                 await state.clear()
#             else:
#                 await callback.answer("❌ Не удалось добавить голос")
#         except Exception as e:
#             logger.error(f"Ошибка при голосовании: {e}")
#             await callback.answer("⚠️ Произошла ошибка")
    
#     async def change_tracks(self, message: Message = None, callback: CallbackQuery = None, state: FSMContext = None):
#         """Изменить голоса пользователя"""
#         # TODO: Реализовать логику изменения голосов
#         if callback:
#             await callback.answer("Функция в разработке")
#         elif message:
#             await message.answer("Функция изменения голосов в разработке")

# class Handlers:
#     def __init__(self, dp, methods, keyboards):
#         self._dp = dp
#         self._methods = methods
#         self._keyboards = keyboards
    
#     async def _start_handler(self, message: Message, state: FSMContext):
#         """Обработчик команды /start"""
#         await state.clear()
#         await message.answer(
#             "🎵 Добро пожаловать в музыкальный бот для дискотеки!\n\n"
#             "Выберите действие из меню ниже:",
#             reply_markup=self._keyboards.main_menu_keyboard()
#         )
    
#     async def _cancel_handler(self, message: Message, state: FSMContext):
#         """Обработчик команды /cancel"""
#         await self._start_handler(message, state)
    
#     async def _listening_callbacks(self, callback: CallbackQuery, state: FSMContext):
#         """Обработчик callback запросов"""
#         data = callback.data
        
#         if data == "no_action":
#             await callback.answer()
#             return
            
#         try:
#             if data == "left":
#                 await self._methods.show_tracks(callback, state, "left")
                
#             elif data == "right":
#                 await self._methods.show_tracks(callback, state, "right")
                
#             elif data == "accept_vote":
#                 await self._methods.vote_track(callback, state)
                    
#             elif data == "back":
#                 await self._start_handler(callback.message, state)
                
#             elif data == "change_tracks":
#                 await self._methods.change_tracks(callback=callback, state=state)
                
#         except Exception as e:
#             logger.error(f"Ошибка в callback обработчике: {e}")
#             await callback.answer("⚠️ Произошла ошибка")
    
#     async def _text_handler(self, message: Message, state: FSMContext):
#         """Обработчик текстовых сообщений"""
#         text = message.text.strip()
        
#         if text == "Добавить":
#             await state.set_state(UserStates.add_track)
#             await message.answer(
#                 "Отправьте ссылку на трек (Яндекс.Музыка):",
#                 reply_markup=self._keyboards.back_keyboard()
#             )
            
#         elif text == "Голосовать":
#             await self._methods.show_tracks(message, state)
            
#         elif text == "Мои голоса":
#             await self._methods.check_my_votes(message)
            
#         elif text == "Статистика":
#             await self._methods.check_stat(message)
            
#         elif text == "Справка":
#             await self._methods.show_help(message)
            
#         elif text == "Написать админу":
#             await state.set_state(UserStates.chatting_admin)
#             await message.answer(
#                 "Напишите сообщение для администратора:",
#                 reply_markup=self._keyboards.back_keyboard()
#             )
            
#         elif text == "Назад":
#             await self._start_handler(message, state)
            
#         else:
#             current_state = await state.get_state()
            
#             if current_state == UserStates.add_track:
#                 await self._methods.add_track(message, state)
                
#             elif current_state == UserStates.chatting_admin:
#                 await self._methods.send_message_to_admin(message, state)
                
#             elif current_state == UserStates.vote_track:
#                 await self._methods.show_track_info(message, state)
                
#             else:
#                 # Пробуем обработать как номер трека, если пользователь хочет проголосовать
#                 if text.isdigit():
#                     # Сначала покажем треки, чтобы пользователь видел номера
#                     await self._methods.show_tracks(message, state)
#                     await message.answer("Введите номер трека из списка выше:")
#                     await state.set_state(UserStates.vote_track)
#                 else:
#                     await message.answer(
#                         "Пожалуйста, используйте кнопки меню или введите номер трека",
#                         reply_markup=self._keyboards.main_menu_keyboard()
#                     )
    
#     async def reg_handlers(self):
#         """Регистрация обработчиков"""
#         logger.info("Регистрация обработчиков...")
        
#         self._dp.message.register(self._start_handler, Command("start"))
#         self._dp.message.register(self._cancel_handler, Command("cancel"))
#         self._dp.callback_query.register(self._listening_callbacks)
#         self._dp.message.register(self._text_handler)
        
#         logger.info("Обработчики зарегистрированы")

# class MainBot:
#     def __init__(self):
#         # Инициализация основных компонентов
#         self._storage = MemoryStorage()
#         self._bot = Bot(token=Config.TOKEN)
#         self._dp = Dispatcher(storage=self._storage)
#         self._settings = Settings()
        
#         # Инициализация вспомогательных классов
#         self._keyboards = Keyboards()
#         self._methods = Methods(self._settings, self._keyboards)
#         self._handlers = Handlers(self._dp, self._methods, self._keyboards)
    
#     async def run(self):
#         """Запуск бота"""
#         try:
#             logger.info("Запуск бота...")
            
#             # Инициализация настроек
#             await self._settings.init()
            
#             # Регистрация обработчиков
#             await self._handlers.reg_handlers()
            
#             # Запуск polling
#             logger.info("Бот запущен и готов к работе")
#             await self._dp.start_polling(self._bot)
            
#         except Exception as e:
#             logger.error(f"Критическая ошибка запуска бота: {e}", exc_info=True)
#             raise
#         finally:
#             # Корректное завершение
#             await self._bot.session.close()
#             await self._settings.close()

# if __name__ == "__main__":
#     try:
#         # Создание и запуск бота
#         main_bot = MainBot()
#         asyncio.run(main_bot.run())
        
#     except KeyboardInterrupt:
#         logger.info("Бот остановлен пользователем")
#     except Exception as e:
#         logger.error(f"Фатальная ошибка: {e}", exc_info=True)


# main.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import Config
from settings import Settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# ----------------------- FSM -----------------------
class UserStates(StatesGroup):
    add_track = State()
    vote_track = State()
    chatting_admin = State()


# ----------------------- BOT CLASS -----------------------
class MusicBot:
    def __init__(self):
        self.bot = Bot(token=Config.TOKEN)
        self.dp = Dispatcher(storage=MemoryStorage())
        self.settings = Settings()

        self._register_handlers()

    # ----------------------- HANDLERS -----------------------
    def _register_handlers(self):

        @self.dp.message(Command("start"))
        async def start_cmd(msg: Message, state: FSMContext):
            await state.clear()
            await msg.answer(
                "🎵 Привет! Выберите действие:",
                reply_markup=self.main_menu()
            )

        @self.dp.message(Command("cancel"))
        async def cancel_cmd(msg: Message, state: FSMContext):
            await start_cmd(msg, state)

        @self.dp.message()
        async def text_handler(msg: Message, state: FSMContext):
            text = msg.text.strip()
            st = await state.get_state()

            # -- Кнопки меню --
            if text == "Добавить":
                await state.set_state(UserStates.add_track)
                await msg.answer("Пришлите ссылку на трек:")
                return

            if text == "Голосовать":
                await self.show_tracks(msg)
                return

            if text == "Мои голоса":
                votes = await self.settings.get_my_votes(msg.from_user.id)
                await msg.answer("\n".join(votes) if votes else "Голосов нет.")
                return

            if text == "Статистика":
                await self.show_stats(msg)
                return

            if text == "Написать админу":
                await state.set_state(UserStates.chatting_admin)
                await msg.answer("Введите сообщение для администратора:")
                return

            # -- Логика состояний --
            if st == UserStates.add_track.state:
                await self.process_add_track(msg, state)
                return

            if st == UserStates.chatting_admin.state:
                await self.send_to_admin(msg, state)
                return

            if st == UserStates.vote_track.state:
                await self.process_vote_selection(msg, state)
                return

            # иначе
            await msg.answer("Не понял. Используйте кнопки меню.")

    # ----------------------- UI ELEMENTS -----------------------
    @staticmethod
    def main_menu():
        from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
        return ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Добавить")],
                [KeyboardButton(text="Голосовать")],
                [KeyboardButton(text="Мои голоса")],
                [KeyboardButton(text="Статистика")],
                [KeyboardButton(text="Написать админу")],
            ],
            resize_keyboard=True
        )

    @staticmethod
    def vote_keyboard():
        from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="Проголосовать", callback_data="vote")]
            ]
        )

    # ----------------------- LOGIC -----------------------
    async def process_add_track(self, msg: Message, state: FSMContext):
        user_id = msg.from_user.id

        if not await self.settings.check_member(user_id):
            await self.settings.create_user(user_id)

        if await self.settings.check_ban(user_id):
            await msg.answer("Вы уже достигли лимита.")
            await state.clear()
            return

        track_id = self.settings.extract_id(msg.text)
        if not track_id:
            await msg.answer("Неверная ссылка.")
            return

        data = await self.settings.get_data([track_id])
        if not data:
            await msg.answer("Не удалось получить данные о треке.")
            return

        exist = await self.settings.check_track(track_id)
        await self.settings.update_tracks(exist, data[0], user_id)

        await msg.answer("Трек добавлен!")
        await state.clear()

    async def show_tracks(self, msg: Message):
        tracks = await self.settings.get_all_tracks()
        if not tracks:
            await msg.answer("Треков пока нет.")
            return

        lines = [f"{i+1}. {t['title']} — {t['authors']} ({t['votes']} голосов)"
                 for i, t in enumerate(tracks)]

        await msg.answer(
            "🎵 Список треков:\n" + "\n".join(lines) +
            "\n\nВведите номер трека, за который хотите проголосовать:"
        )
        await self.dp.fsm.get_context(msg.from_user.id).set_state(UserStates.vote_track)

    async def process_vote_selection(self, msg: Message, state: FSMContext):
        try:
            num = int(msg.text.strip())
        except:
            await msg.answer("Введите номер трека.")
            return

        tracks = await self.settings.get_all_tracks()
        if not (1 <= num <= len(tracks)):
            await msg.answer("Нет такого номера.")
            return

        track = tracks[num - 1]
        await state.update_data(track_id=track["id"])

        await msg.answer(
            f"Вы хотите проголосовать за:\n{track['title']} - {track['authors']}",
            reply_markup=self.vote_keyboard()
        )

        # ---------------- CALLBACK HANDLER ----------------
        async def vote_callback(callback: CallbackQuery, state: FSMContext):
            data = await state.get_data()
            track_id = data.get("track_id")
            user_id = callback.from_user.id
    
            ok = await self.settings.add_vote(user_id, track_id)
            if ok:
                await callback.message.edit_text("Голос принят!")
            else:
                await callback.message.edit_text("Вы уже голосовали за этот трек.")
    
            await state.clear()
            await callback.answer()
    
        # Регистрация
        self.dp.callback_query.register(
            vote_callback,
            lambda c: c.data == "vote"
        )


    async def show_stats(self, msg: Message):
        tracks = await self.settings.get_all_tracks()
        if not tracks:
            await msg.answer("Статистики нет.")
            return

        total = sum(t["votes"] for t in tracks)
        text = "📊 Статистика:\n"
        for i, t in enumerate(tracks, 1):
            pct = (t["votes"] / total * 100) if total else 0
            text += f"{i}. {t['title']} ({t['votes']} голосов — {pct:.1f}%)\n"

        await msg.answer(text)

    async def send_to_admin(self, msg: Message, state: FSMContext):
        if Config.ADMIN_ID:
            try:
                await msg.forward(Config.ADMIN_ID)
                await msg.answer("Сообщение отправлено!")
            except:
                await msg.answer("Ошибка отправки администратору.")
        await state.clear()

    async def run(self):
        await self.settings.init()
        await self.dp.start_polling(self.bot)


# ----------------------- MAIN -----------------------
if __name__ == "__main__":
    try:
        asyncio.run(MusicBot().run())
    except KeyboardInterrupt:
        pass