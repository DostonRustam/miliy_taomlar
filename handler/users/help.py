from aiogram import types, Router, F
from aiogram.filters import Command
from keyboard.default_keyboard import main_two, stop_menu, main_keyboard

router = Router()

@router.message(F.text == "⚙️ Sozlamalar"  )
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_two(),
                         text="⚙️ Sozlamalar"
                         )


@router.message(F.text == "🌐 Tilni o'zgartirish"  )
async def start_message(message: types.Message):
    await message.answer(reply_markup=stop_menu(),
                         text="Tilni tanlang"
                         )


@router.message(F.text == "⬅️ Orqaga")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_two(),
                         text="Ortga qaytdingiz"
                         )


@router.message(F.text == "↪ Orqaga")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_keyboard(),
                         text="🏠 Bosh menyu"
                         )




