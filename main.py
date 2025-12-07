
import logging
from config import Config
from settings import Settings
import aiogram
import asyncio
from aiogram import Bot, Dispatcher


logging.basicConfig(
    level=logging.INFO,
    format='| %(asctime)s | %(name)s | %(levelname)s | %(message)s',
    filename=".log",
    filemode="a",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)

class DBot:
    def __init__(self, settings: Settings):
        try:
            self._settings = settings
            self._bot = Bot(Config.TOKEN)
            self._dp = Dispatcher(self._bot)
            logger.info("Бот инициализирован успешно")

        except Exception as e:
            logger.error(f"Ошибка инициализации бота: {e}")

    async def _is_url(self, message: aiogram.types.Message) -> bool:
        return await self._settings.is_url(message.text)
        #просто сделать проверку ссылка ли это на я.м. и все, возвращать буль

    async def _bot_process(self,):
        @self._dp.message_handler(commands=["start"])
        async def start(message: aiogram.types.Message):
            await message.answer("кидай ссылку на трек из я.м. ты можешь кинуть 3 трека")
        
        @self._dp.message_handler(content_types=["text"]) # чтение сообщения
        async def get_messages(message: aiogram.types.Message):
            await message.answer("Обрабатываю...")
            user_exist = await self._settings.check_member(message.from_user.id)
            print(user_exist)
            if not user_exist:
                await self._settings.create_user(message.from_user.id)
            ban = await self._settings.check_ban(id=message.from_user.id)
            print(ban)
            if not ban:
                verify = await self._is_url(message) 
                print(verify)
                if verify: # проверка на ссылку
                    url_id = self._settings.get_id(message.text)
                    print(url_id)
                    if url_id:
                        
                        data = await self._settings.get_data([url_id], message.from_user.id)
                        if data:
                            check = await self._settings.check_track(id=url_id)
                            
                            if check:
                            
                                exist = True
                            else:
                                exist = False

                            
                            for track in data:
                                status = await self._settings.update_tracks(exist=exist, track=track, user_id=message.from_user.id)
                                
                                if status:
                                    await message.answer( "Трек принят успешно")
                                else: 
                                    await message.answer("Не удалось добавить трек")

                else:   
                    await message.answer("не подходит по формату, нужна ссылка с яндекс музыки")
            else:
                            await message.answer("Вы уже достигли лимита")
        await self._dp.start_polling()
    async def run(self): 
        try:
            await asyncio.gather(self._settings.init(), self._bot_process())
            
        except Exception as e:
            logger.error(f"Ошибка запуска бота: {e}")

if __name__ == "__main__":
    try:
        settings = Settings()
        dbot = DBot(settings)
        asyncio.run(dbot.run())
    except Exception as e:
        logger.error(f"Ошибка запуска бота: {e}")


