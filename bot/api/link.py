import aiohttp
from aiogram import types

API_URL = "http://localhost:8000/api/telegram/link/"

async def link_telegram(message: types.Message, code: str):
    payload = {
        "code": code,
        "telegram_id": message.from_user.id
    }

    async with aiohttp.ClientSession() as session:
        async with session.post(API_URL, json=payload) as resp:
            if resp.status == 200:
                await message.answer("✅ Telegram успешно привязан!")
            else:
                await message.answer("❌ Неверный или использованный код")