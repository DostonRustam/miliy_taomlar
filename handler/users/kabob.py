from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboard.default_keyboard import main_two, stop_menu, main_keyboard, orqa, suyq_menu, suyq_2_menu, orka, ora, \
    bbq_menu, bbq_2_menu, orkd, kabob_menu, orkl

router = Router()

tovuqli_kabob = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQUUA38HdaCa_aJnsq0mi2qADgBQbQETMBzZplW0M93RFgi5fe2tGUTFYEBuZ4plwl9d4U&usqp=CAU"
jaz_kabob = "https://dostavo4ka.uz/upload-file/2021/07/05/6226/750x750-5a3829f5-e1cb-40dd-bf54-4dc77b5ea9bf.jpg"
qiymalik_kabob = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRrxz_Ap6g7LHcLjZ-5vQS1SnRXl54GDVxPfg&s"

class OrderState(StatesGroup):
    quantity = State()

@router.message(F.text == "tovuqli kabob"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=tovuqli_kabob,
        reply_markup=orkl(),
        caption="""tovuqli kabob

tovuq go'shtidan

Narxi: 30 000 Сум"""
                         )

    await state.update_data(product="tovuqli kabob", price=30000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "jaz kabob"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=jaz_kabob,
        reply_markup=orkl(),
        caption="""jaz kabob

mol go'shti va qo'y go'shti dumbasi

Narxi: 35 000 Сум"""
                         )

    await state.update_data(product="jaz kabob", price=35000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "qiymalik kabob"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=qiymalik_kabob,
        reply_markup=orkl(),
        caption="""qiymalik kabob

mol go'shtidan

Narxi: 35 000 Сум"""
                         )

    await state.update_data(product="qiymalik kabob", price=35000)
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

@router.message(F.text == "🔚 ortka")
async def start_message(message: types.Message):
    await message.answer(reply_markup=bbq_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🔚ortka")
async def start_message(message: types.Message):
    await message.answer(reply_markup=bbq_2_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🔚ortqa")
async def start_message(message: types.Message):
    await message.answer(reply_markup=kabob_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_keyboard(),
                         text="🏠 Bosh menyu"
                         )
