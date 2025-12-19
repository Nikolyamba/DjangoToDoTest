from aiogram import F, types
from asgiref.sync import sync_to_async

from bot.main import dp
from todo.models import User, Task

@dp.message(F.text.casefold() == "Узнать текущие задачи")
async def get_tasks(message: types.Message):
    tg_id = message.from_user.id
    user = await sync_to_async(User.objects.get)(telegram_id=tg_id)
    tasks = await sync_to_async(list)(Task.objects.filter(user=user))

    if not tasks:
        await message.answer('У вас ещё нет ни одной задачи!')
        return

    response = 'Ваши задачи: '
    for task in tasks:
        response += (
            f"\n📌 {task.title}\n"
            f"Описание: {task.description or '—'}\n"
            f"Дедлайн: {task.due_date}\n"
            f"Создано: {task.created_at}\n"
            f"Статус: {'✅' if task.completed else '⏳'}\n"
        )

    await message.answer(response)