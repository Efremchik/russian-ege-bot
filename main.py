import asyncio
from aiogram import Bot, Dispatcher, types
from config import TOKEN
from tasks.udareniya import register_udareniya_handlers
from aiogram.filters import Command
from keyboards import main_menu, back_menu, start_menu
from moving import register_menu

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Главное меню",
        reply_markup=start_menu

    )
register_udareniya_handlers(dp)
register_menu(dp)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())