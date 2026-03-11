from aiogram import types, Dispatcher

from keyboards import *

def register_menu(dp: Dispatcher):
    async def menu_task(message: types.Message):
        print(message.from_user.username)
        await message.answer("Номера", reply_markup=main_menu)

    async def back(message: types.Message):
        await message.answer("Выбор задания", reply_markup=main_menu)

    async def menu(message: types.Message):
        print(message.from_user.username)
        await message.answer("Главное меню", reply_markup=start_menu)

    dp.message.register(menu_task, lambda message: message.text == "Номера")
    dp.message.register(back, lambda message: message.text == "Назад")
    dp.message.register(menu, lambda message: message.text == "Главное меню")

