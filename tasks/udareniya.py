from aiogram import types, Dispatcher

from keyboards import *
from config import number4, BUK
import random

with open(number4, 'r', encoding='utf-8') as f:
    words = [x.strip() for x in f]

xyu = []

for x in words:
    a1 = []
    for x1 in x:
        if x1 in BUK:
            a1.append(x1)
    xyu.append(a1)

number = []
for x in xyu:
    for x1 in range(len(x)):
        if x[x1] != x[x1].lower():
            number.append(x1 + 1)

book1 = [[number[x], words[x]] for x in range(len(words))]
book = {words[x].lower(): book1[x] for x in range(len(words))}

temp_words = {}
current_word = {}

def get_next_word(user_id, book, temp_words, current_word): #Генерация нового списка слов
    """
    Возвращает следующее слово пользователю.
    book — словарь {слово.lower(): [номер ударения, слово хайер]}
    temp_words — временный список слов
    current_word — текущее слово пользователя
    """
    if user_id not in temp_words or not temp_words[user_id]:
        temp_words[user_id] = list(book.keys())
        random.shuffle(temp_words[user_id])
    next_word = temp_words[user_id].pop()
    current_word[user_id] = next_word
    return next_word

def register_udareniya_handlers(dp: Dispatcher): #Главная функция 4 задания

    async def start_task(message: types.Message):
        word = get_next_word(message.from_user.id, book, temp_words, current_word)
        await message.answer(f'Какое ударение в слове "{word}"?\nНапиши номер гласной.', reply_markup=back_menu)

    async def check_answer(message: types.Message):
        user_id = message.from_user.id
        word = current_word.get(user_id)
        if not word:
            return
        if message.text.isdigit():
            answer = int(message.text)
            if answer == book[word][0]:
                await message.answer("Правильно!✅")
                print("Правильно - ", answer, book[word])
            else:
                await message.answer(f"Неправильно\nПравильный ответ: {book[word][1]}❌")
                print("Неправильно - ", answer, book[word])
            current_word.pop(message.from_user.id, None)
            # выдаём новое слово
            next_word = get_next_word(user_id, book, temp_words, current_word)
            await message.answer(f'Следующее слово: "{next_word}"')

    dp.message.register(start_task, lambda message: message.text == "Ударение")
    dp.message.register(check_answer, lambda message: message.text.isdigit())