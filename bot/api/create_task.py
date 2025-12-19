from datetime import datetime

from aiogram import F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from asgiref.sync import sync_to_async

from bot.keyboard import kb_back, kb_menu
from bot.main import dp
from todo.models import Task, User, Category


class CreateTask(StatesGroup):
    title = State()
    description = State()
    due_date = State()
    category = State()

@dp.message(F.text.casefold() == "Создать новую задачу")
async def create_task_start(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Введите название задачи:",
        reply_markup=kb_back
    )
    await state.set_state(CreateTask.title)

@dp.message(CreateTask.title)
async def get_title(message: types.Message, state: FSMContext):
    if message.text == "⬅️ Назад":
        await state.clear()
        await message.answer("Вы в меню", reply_markup=kb_menu)
        return

    await state.update_data(title=message.text)
    await message.answer("Введите описание задачи:")
    await state.set_state(CreateTask.description)

@dp.message(CreateTask.description)
async def get_description(message: types.Message, state: FSMContext):
    if message.text == "⬅️ Назад":
        await message.answer("Введите название задачи:")
        await state.set_state(CreateTask.title)
        return

    await state.update_data(description=message.text)
    await message.answer("Введите дедлайн (YYYY-MM-DD HH:MM):")
    await state.set_state(CreateTask.due_date)

@dp.message(CreateTask.due_date)
async def get_due_date(message: types.Message, state: FSMContext):
    if message.text == "⬅️ Назад":
        await message.answer("Введите описание задачи:")
        await state.set_state(CreateTask.description)
        return

    try:
        due_date = datetime.strptime(message.text, "%Y-%m-%d %H:%M")
    except ValueError:
        await message.answer("Неверный формат. Пример: 2025-01-20 18:00")
        return

    await state.update_data(due_date=due_date)
    await message.answer("Введите категорию:")
    await state.set_state(CreateTask.category)

@dp.message(CreateTask.category)
async def finish_task(message: types.Message, state: FSMContext):
    if message.text == "⬅️ Назад":
        await message.answer("Введите дедлайн:")
        await state.set_state(CreateTask.due_date)
        return

    data = await state.get_data()
    tg_id = message.from_user.id

    user = await sync_to_async(User.objects.get)(telegram_id=tg_id)

    category, _ = await sync_to_async(Category.objects.get_or_create)(
        title=message.text.strip(),
        user=user
    )

    task = await sync_to_async(Task.objects.create)(
        title=data["title"],
        description=data["description"],
        due_date=data["due_date"],
        user=user
    )

    await sync_to_async(task.categories.add)(category)

    await state.clear()
    await message.answer(
        f"✅ Задача «{task.title}» создана!\n"
        f"Категория: {category.title}",
        reply_markup=kb_menu
    )