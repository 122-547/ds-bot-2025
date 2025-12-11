import logging
from config import Config
from settings import Settings
import aiogram
import asyncio
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter
from aiogram.fsm.storage.memory import MemoryStorage
from typing import Optional
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton


logging.basicConfig(
    level=logging.INFO,
    format='| %(asctime)s | %(name)s | %(levelname)s | %(message)s',
    filename=".log",
    filemode="a",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


#========================================================================================================
#========================================== КЛАВИАТУРЫ -=================================================
#========================================================================================================



class Keyboards:
    def main_menu_keyboard(self):
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Добавть")],
                [KeyboardButton(text="Проголосовать")],
                [KeyboardButton(text="Мои треки")],
                [KeyboardButton(text="Статистика")],
                [KeyboardButton(text="Справка")],
                [KeyboardButton(text="Чат с админом")]
            ],
            resize_keyboard=True,
            one_time_keyboard=True,
            input_field_placeholder="Выберете действие..."
        )
        return keyboard
    
    def left_board_scroll_tracks_inline_keyboard(self,):
        keyboard = InlineKeyboardMarkup(
            keyboard=[
                [InlineKeyboardButton(text="Назад", callback_data="back")],
                [InlineKeyboardButton(text=">>", callback_data="scroll_right")]
            ],
        )
        return keyboard

    def right_board_scroll_tracks_inline_keyboard(self,):
        keyboard = InlineKeyboardMarkup(
            keyboard=[
                [InlineKeyboardButton(text="<<", callback_data="scroll_left")],
                [InlineKeyboardButton(text="Назад", callback_data="back")],
            ]
        )
        return keyboard
    
    def main_board_scroll_tracks_inline_keyboard(self,):
        keyboard = InlineKeyboardMarkup(
            keyboard=[
                [InlineKeyboardButton(text="<<", callback_data="scroll_left")],
                [InlineKeyboardButton(text="Назад", callback_data="back")],
                [InlineKeyboardButton(text=">>", callback_data="scroll_right")]

            ]
        )
        return keyboard

    def back_to_main_menu_keyboard(self,):
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Назад")]
            ],
            resize_keyboard=True,
            one_time_keyboard=True
        )
        return keyboard
    
    def confirm_vote_keyboard(self,):
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="Проголосовать")],
                [KeyboardButton(text="Назад")]
            ],
            resize_keyboard=True,
            one_time_keyboard=True
        )
        return keyboard




#========================================================================================================
#============================================= МЕТОДЫ ===================================================
#========================================================================================================


class DBot_methods:
    def __init__(self, settings: Settings , storage: MemoryStorage):
        self._settings = settings
        self._storage = storage

    async def add_track(self, message: Message):
        await message.answer("Обрабатываю...")
        user_exist = await self._settings.check_member(message.from_user.id)
        if not user_exist:
            await self._settings.create_user(message.from_user.id)
        ban = await self._settings.check_ban(id=message.from_user.id)
        if not ban:
            
            url_id = self._settings.get_id(message.text)
            if url_id:
                data = await self._settings.get_data([url_id], message.from_user.id)
                if data:
                    check = await self._settings.check_track(id=url_id)
                    if check:
                        exist = True
                    else:
                        exist = False
                    
                    for track in data:
                        status = await self._settings.update_tracks(
                            exist=exist, 
                            track=track, 
                            user_id=message.from_user.id
                        )
                        
                        if status:
                            await message.answer("Трек принят успешно")
                        else: 
                            await message.answer("Не удалось добавить трек")
        
        else:
            await message.answer("Вы уже достигли лимита")

    async def add_vote(self, message: Message, track: dict):
        await message.answer("Обрабатываю...")
        user_exist = await self._settings.check_member(message.from_user.id)
        if not user_exist:
            await self._settings.create_user(message.from_user.id)
        ban = await self._settings.check_ban(id=message.from_user.id)
        if not ban:
                status = await self._settings.update_tracks(exist=True, track=track, user_id=message.from_user.id)
                
                if status:
                    await message.answer("Голос добавлен успешно")
                else: 
                    await message.answer("Не удалось добавить голос")
        else:
            await message.answer("Вы уже достигли лимита")
        
    async def vote_list(self, message: Message, change: bool = False, way=None, position: int = 0, bot_messge: Optional[Message] = None):
        tracks = await self._settings.get_all_tracks()
        track_list = self._settings.create_track_list(tracks)
        if not change and way is None:  
            message_text = f"**УЖЕ СУЩЕСТВУЮЩИЕ ТРЕКИ** \tЛист: {position+1}\n```" + '\n'.join(track_list[position]) + "```"
            await message.answer(message_text, reply_markup=Keyboards.left_board_scroll_tracks_inline_keyboard)

        else:
            if way == "left":
                posititon -= 1
            if way == "right":
                position += 1
            message_text = f"**УЖЕ СУЩЕСТВУЮЩИЕ ТРЕКИ** \tЛист: {position+1}\n```" + '\n'.join(track_list[position]) + "```"
            

    async def check_my_votes(self, message: Message):
        pass
    async def check_public_stat(self, message: Message):
        pass
    async def help_info(self, message: Message):
        pass
    async def report_to_dev(self, message: Message):
        pass





#========================================================================================================
#============================================= ЗАПУСК БОТА ==============================================
#========================================================================================================



class DBot:
    def __init__(self, settings: Settings, methods: DBot_methods, storage: MemoryStorage, keyboards: Keyboards):
        try:
            self._keyboards = keyboards
            self._storage = storage
            self._methods = methods
            self._settings = settings
            self._bot = Bot(token=Config.TOKEN)
            self._dp = Dispatcher(storage=self._storage)
            logger.info("Бот инициализирован успешно")

            self.storage.set_data("state", None)

        except Exception as e:
            logger.error(f"Ошибка инициализации бота: {e}")

    async def _is_url(self, message_text: str) -> bool:
        return await self._settings.is_url(message_text)
        # просто сделать проверку ссылка ли это на я.м. и все, возвращать буль

    async def _catching_callbacks(self, callback: CallbackQuery):
        data = callback.data
        if data == "left":
            pass
        elif data == "right":
            await self._methods.vote_list()
        elif data == "back":
            pass
        elif data == "reject_vote":
            pass
        elif data == "confirm_vote":
            pass

    async def _start_handler(self, message: Message):
        logger.info("Получено новое сообщение /start")
        await message.answer("Вы в главном меню, выберите действие:", reply_markup=self._keyboards.main_menu_keyboard())
        
    async def _cancel_handler(self, message: Message):
        await self._start_handler(message)

    async def _text_content_process(self, message: Message):
        text = message.text
        state = self._storage.get_data("state")
        if state == "add_track":
            if await self._is_url(text):
                await self._methods.add_track(message)
            else:
                await message.answer("Это не ссылка на Я.Музыку")
 

        elif state == "vote_track":
            await self._methods.add_vote(message)

        elif state == "chatting_admin":
            await self._methods.report_to_dev(message)

    async def _handler_text(self, message: Message):


        if message.text == "Назад":
            await self._start_handler(message)
        
        if message.text == "Добавть трек":
            await message.answer("Кидай ссылку", reply_markup=self._keyboards.back_to_main_menu_keyboard())
            self._storage.set_data("state", "add_track")

        elif message.text == "Проголосовать":
            # await message.answer("выбирай", reply_markup=Keyboards.left_board_scroll_tracks_inline_keyboard())
            await self._methods.vote_list(message)
            self._storage.set_data("state", "vote_track")

        elif message.text == "Мои голоса":
            await self._methods.check_my_votes(message)

        elif message.text == "Статистика":
            await self._methods.check_public_stat(message)

        elif message.text == "Справка":
            await self._methods.help_info(message)

        elif message.text == "Написать админу":
            await message.answer("Пиши че...", reply_markup=self._keyboards.back_to_main_menu_keyboard())
            self._storage.set_data("state", "chatting_admin")

        else:
            await self._text_content_process(message)





    async def _setup_handlers(self):
        self._dp.message.register(self._start_handler, Command("start"))
        self._dp.message.register(self._cancel_handler, Command("cancel"))
        self._dp.callback_query.register(self._catching_callbacks)
        self._dp.message.register(self._handler_text)

    async def run(self): 
        try:
            # Инициализируем настройки
            await self._settings.init()
            
            # Настраиваем обработчики
            await self._setup_handlers()
            
            # Запускаем бота
            await self._dp.start_polling(self._bot)
            
        except Exception as e:
            logger.error(f"Ошибка запуска бота: {e}")
        finally:
            # Закрываем сессию бота при завершении
            await self._bot.session.close()

if __name__ == "__main__":
    try:
        
        settings = Settings()
        storage = MemoryStorage()
        keyboards = Keyboards()
        methods = DBot_methods(settings=settings, storage=storage)
        dbot = DBot(settings=settings, methods=methods, storage=storage, keyboards=keyboards)
        asyncio.run(dbot.run())
    except Exception as e:
        logger.error(f"Ошибка запуска бота: {e}")



