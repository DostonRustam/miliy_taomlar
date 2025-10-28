from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboard.default_keyboard import (main_two, stop_menu, main_keyboard, orqa, suyq_menu, suyq_2_menu, orka, ora,
                                       bbq_menu, opl, muz_menu)

router = Router()

muz = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT2n9Vs9NNzOaUPzsfZN4C3bdLLQXnK-ay2vQ&s"
muz_s = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSAI_WErg3Z20qQdV7H0awZwIOrtZ3WO-OT_znjghYP-EwIJ_fZmPBYVubPneFYFluutjc&usqp=CAU"
gil = "https://safiabakery.uz/uploads/products/74351743080212.jpg"
chos = "https://safiabakery.uz/uploads/products/362_1719310460.jpg"
qulpnay = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTsaZqzu4Pghx7Gid_Xaxiz-pKKWc7pFj-8DQ&s"


class OrderState(StatesGroup):
    quantity = State()

@router.message(F.text == "muzqaymoq set"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=muz_s,
        reply_markup=opl(),
        caption="""muzqaymoq set

fruktoviy

Narxi: 100 000 Сум"""
                         )
    await state.update_data(product="muzqaymoq set", price=100000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "muzqaymoq"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=muz,
        reply_markup=opl(),
        caption="""muzqaymoq

qitmiri

Narxi: 50 000 Сум"""
                         )

    await state.update_data(product="muzqaymoq", price=50000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "giloslik to'rt"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=gil,
        reply_markup=opl(),
        caption="""giloslik to'rt

qizlani ajali

Narxi: 30 000 Сум"""
                         )

    await state.update_data(product="giloslik to'rt", price=30000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "chocolate to'rt"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=chos,
        reply_markup=orka(),
        caption="""chocolate to'rt

shikaladli

Narxi: 25 000 Сум"""
                         )

    await state.update_data(product="chocolate to'rt", price=25000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)



@router.message(F.text == "qulubnaylik to'rt"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=qulpnay,
        reply_markup=orka(),
        caption="""qulubnaylik to'rt

qulubnaylik

Narxi: 25 000 Сум"""
                         )
    await state.update_data(product="qulubnaylik to'rt", price=25000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)





@router.message(OrderState.quantity)
async def calculate_quantity(message: types.Message, state: FSMContext):

    if not message.text.isdigit():
        return await message.answer("❌ Faqat son kiriting! (1–10)")

    quantity = int(message.text)
    if quantity < 1 or quantity > 10:
        return await message.answer("❌ Miqdor faqat 1 dan 10 gacha bo‘lishi kerak!")

    data = await state.get_data()
    product = data.get("product")
    price = data.get("price")
    total = price * quantity

    await message.answer(
        f"✅ Buyurtma qabul qilindi!\n\n"
        f"🍽 Taom: {product}\n"
        f"🔢 Miqdor: {quantity} ta\n"
        f"💵 1 dona narxi: {price:,} so'm\n"
        f"💰 Umumiy summa: {total:,} so'm"
    )

    await state.clear()



# ----------------------------------------------------------------------------------------

@router.message(F.text == "🔚 Ortga")
async def start_message(message: types.Message):
    await message.answer(reply_markup=suyq_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🔚 Ortka")
async def start_message(message: types.Message):
    await message.answer(reply_markup=suyq_2_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "ortga ")
async def start_message(message: types.Message):
    await message.answer(reply_markup=muz_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_keyboard(),
                         text="🏠 Bosh menyu"
                         )