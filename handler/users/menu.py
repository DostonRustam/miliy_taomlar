from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard

router = Router()

@router.message(F.text == "📦 Buyurtmalarim")
async def start_message(message: types.Message):
    await message.answer(text="nma buyurtma qilasz")





