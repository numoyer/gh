import asyncio
import random
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "bdd"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# 1
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Привет"), KeyboardButton(text="Пока")],
            [KeyboardButton(text="Как дела?")]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите действие", reply_markup=kb)

@dp.message(F.text.in_({"Привет", "Пока", "Как дела?"}))
async def reply_handler(message: types.Message):
    await message.answer(message.text)

# 2
@dp.message(Command("colors"))
async def colors_handler(message: types.Message):
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Красный"), KeyboardButton(text="Зелёный")],
            [KeyboardButton(text="Синий")]
        ],
        resize_keyboard=True
    )
    await message.answer("Выберите цвет", reply_markup=kb)

@dp.message(F.text.in_({"Красный", "Зелёный", "Синий"}))
async def color_reply_handler(message: types.Message):
    await message.answer(f"Вы выбрали: {message.text}")

# 3
@dp.message(Command("numbers"))
async def numbers_handler(message: types.Message):
    await message.answer("Введите число:")

@dp.message(F.text.regexp(r"^\d+$"))
async def numbers_count_handler(message: types.Message):
    count = int(message.text)
    buttons = []
    for _ in range(count):
        buttons.append([KeyboardButton(text=str(random.randint(1, 100)))])
    kb = ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
    await message.answer(f"Количество кнопок: {count}", reply_markup=kb)

# 4
@dp.message(Command("langs"))
async def langs_handler(message: types.Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Python", callback_data="lang_Python")],
            [InlineKeyboardButton(text="Java", callback_data="lang_Java")],
            [InlineKeyboardButton(text="JavaScript", callback_data="lang_JavaScript")]
        ]
    )
    await message.answer("Выберите язык программирования", reply_markup=kb)

@dp.callback_query(F.data.startswith("lang_"))
async def lang_callback(callback: types.CallbackQuery):
    lang = callback.data.split("_")[1]
    await callback.message.answer(f"Вы выбрали {lang}")
    await callback.answer()

# 5
@dp.message(Command("digits"))
async def digits_handler(message: types.Message):
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="1", callback_data="digit_1"),
                InlineKeyboardButton(text="2", callback_data="digit_2"),
                InlineKeyboardButton(text="3", callback_data="digit_3")
            ],
            [
                InlineKeyboardButton(text="4", callback_data="digit_4"),
                InlineKeyboardButton(text="5", callback_data="digit_5"),
                InlineKeyboardButton(text="6", callback_data="digit_6")
            ]
        ]
    )
    await message.answer("Выберите цифру", reply_markup=kb)

@dp.callback_query(F.data.startswith("digit_"))
async def digit_callback(callback: types.CallbackQuery):
    digit = callback.data.split("_")[1]
    await callback.message.answer(f"Вы нажали на кнопку {digit}")
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())