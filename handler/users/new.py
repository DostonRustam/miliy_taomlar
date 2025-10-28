from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import filil_menu, main_keyboard

buyutma = "https://ik.imagekit.io/mchqdqw79/3d-predstavlenie-pereprodazi-i-rynka.jpg?updatedAt=1760614773853"

router = Router()


@router.message(F.text == "🛍 Buyurtma berish")
async def start_message(message: types.Message):
    await message.answer_photo(
                        photo=buyutma,
                        caption="Buyurtma berish",
                        reply_markup=filil_menu()
                         )


@router.message(F.text == "↩️Ortga")
async def start_message(message: types.Message):
    await message.answer(
                        text="Ortga qayttdiniz",
                        reply_markup=main_keyboard()
                         )


@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(
                        text="Bosh menu",
                        reply_markup=main_keyboard()
                         )





