from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

kb_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Создать новую задачу"),
        ],
        [
            KeyboardButton(text="Узнать текущие задачи"),
        ],
    ],
    resize_keyboard=True, input_field_placeholder="Выберите нужный вариант"
)

kb_back = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="⬅️ Назад")]],
    resize_keyboard=True
)