import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8571869270:AAGVYdasn9Yblg1xb3_Z707cyEKpPFF0UTg"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! Это ПодпискаНаХайп_bot 🌟\nКаталог фильмов и сериалов — /catalog")

@dp.message(Command("catalog"))
async def catalog(message: Message):
    text = "Тестовый каталог:\n\nСериалы:\n1. Ведьмак\n2. Аркейн\n3. Пацаны\n\nФильмы:\n1. Дюна: Часть вторая\n2. Оппенгеймер\n3. Дэдпул и Росомаха\n\nДобавим больше скоро!"
    await message.answer(text)

async def main():
    print("Бот стартовал!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
