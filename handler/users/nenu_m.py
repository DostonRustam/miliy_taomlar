from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import (main_keyboard, filil_menu, suyq_menu,
suyq_2_menu, bbq_menu, bbq_2_menu, kabob_menu, dieta_menu, suv_menu, muz_menu)

router = Router()


@router.message(F.text == "🥣birinchisiga (suyuq ovaqat)")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😋""",
                         reply_markup=suyq_menu())


@router.message(F.text == "🍛ikkinchisiga (assortiment)")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 🤩""",
                         reply_markup=suyq_2_menu())


@router.message(F.text == "🥩BBQ meals (avarage)")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😉""",
                         reply_markup=bbq_menu())


@router.message(F.text == "🍖BBQ meals (big)")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😋""",
                         reply_markup=bbq_2_menu())


@router.message(F.text == "🍗Kabob")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😋""",
                         reply_markup=kabob_menu())


@router.message(F.text == "🥗dieta ovqatlar")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😍""",
                         reply_markup=dieta_menu())


@router.message(F.text == "🍮ichimliklar")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😍""",
                         reply_markup=suv_menu())


@router.message(F.text == "🍰desert")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 😍""",
                         reply_markup=muz_menu())


# -------------------------------------------------------------------

@router.message(F.text == "Ortga 🔚")
async def start_message(message: types.Message):
    await message.answer(text="""Mahsulotni tanlang 🤩""",
                         reply_markup=filil_menu())



@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(text="""🏠 Bosh menyu""",
                         reply_markup=main_keyboard())

