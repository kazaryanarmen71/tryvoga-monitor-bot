import config
import asyncio
import logging

from handlers import router
from database import Database
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties


logging.basicConfig(level=logging.INFO)


async def main():
    db = Database(db_path=config.DB_PATH)

    bot = Bot(token=config.BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    dp["db"] = db

    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())