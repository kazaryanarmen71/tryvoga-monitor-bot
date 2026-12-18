from database import Database

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command, CommandStart


router = Router()


@router.message(CommandStart())
async def start_command(message: Message, db: Database):
    user_id = message.from_user.id
    full_name = message.from_user.full_name

    await message.reply("Hello, from Python script.")