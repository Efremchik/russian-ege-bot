from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

start_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Номера")],
        [KeyboardButton(text="Подсказки (в разработке)")]
              ],
    resize_keyboard=True
)
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Ударение")],
        [KeyboardButton(text="Главное меню")]
              ],
    resize_keyboard=True
)

back_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Главное меню")]
              ],
    resize_keyboard=True
)