from aiogram import types, Router
from aiogram.filters import Command
from keyboard.default_keyboard import main_keyboard

router = Router()

@router.message(Command("start"))
async def start_message(message: types.Message):
    full_name = message.from_user.full_name
    await message.answer(
        text=f"Salom, {full_name}! 👋",
        reply_markup=main_keyboard()
    )
