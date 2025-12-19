import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from dotenv import load_dotenv

from bot.api.link import link_telegram
from bot.keyboard import kb_menu

load_dotenv()

token = os.getenv('TOKEN')

bot = Bot(token = token)

dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):
    args = message.text.split()

    if len(args) == 2:
        code = args[1]
        await link_telegram(message, code)
        return

    await message.answer(
        "Привет! Выберите действие:",
        reply_markup=kb_menu
    )

async def main():
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)

asyncio.run(main())