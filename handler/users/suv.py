from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboard.default_keyboard import main_two, stop_menu, main_keyboard, orqa, suyq_menu, suyq_2_menu, orka, ora, \
    okl, dieta_menu, suv_menu,  ojl

router = Router()

suv = "https://api.lochin.uz/media/file/image/2021-01/a57c7abb-1bb6-433e-bfbc-ce4a56bdad0d.jpg.500x500_q85_crop-scale.jpg"
cofe_e = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQClJT4ubT7GmMLQxBfaTFRA7ImBi7y1yeTIg&s"
cofe = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQKnzr04P9TNLnyt6c8G2KqBlNQlcGag5vdgg&s"
limon_choy = "https://data.daryo.uz/media/2023/10/651f186ece54c.jpg"
kok_choy = "https://oziqovqat.com/uploads/products/3513/YZGtNxCccvms.jpg"
qora_choy = "https://xabar.uz/static/crop/1/2/736_736_95_1223447726.jpg"


class OrderState(StatesGroup):
    quantity = State()

@router.message(F.text == "suv"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=suv,
        reply_markup=ojl(),
        caption="""suv

hydrolife

Narxi: 3 000 Сум"""
                         )

    await state.update_data(product="suv", price=3000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "coffee expresso"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=cofe_e,
        reply_markup=ojl(),
        caption="""coffee expresso

achchiq

Narxi: 15 000 Сум"""
                         )

    await state.update_data(product="coffee expresso", price=15000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)


@router.message(F.text == "coffee"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=cofe,
        reply_markup=ojl(),
        caption="""coffee

kopuchino

Narxi: 13 000 Сум"""
                         )

    await state.update_data(product="coffee", price=13000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)


@router.message(F.text == "limon choy"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=limon_choy,
        reply_markup=ojl(),
        caption="""limon choy

tudor, limon, shakar

Narxi: 8 000 Сум"""
                         )

    await state.update_data(product="limon choy", price=8000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)


@router.message(F.text == "ko'k choy"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=kok_choy,
        reply_markup=ojl(),
        caption="""ko'k choy

tudor

Narxi: 5 000 Сум"""
                         )

    await state.update_data(product="ko'k choy", price=5000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "qora choy"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=qora_choy ,
        reply_markup=ojl(),
        caption="""qora choy

tudor (qora)

Narxi: 5 000 Сум"""
                         )

    await state.update_data(product="qora choy", price=5000)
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

@router.message(F.text == "◀ortqa ")
async def start_message(message: types.Message):
    await message.answer(reply_markup=dieta_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "ortga ↪")
async def start_message(message: types.Message):
    await message.answer(reply_markup=suv_menu(),
                         text="Ortga qaytdingiz"
                         )

@router.message(F.text == "🔚 Ortka")
async def start_message(message: types.Message):
    await message.answer(reply_markup=suyq_2_menu(),
                         text="Ortga qaytdingiz"
                         )


@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_keyboard(),
                         text="🏠 Bosh menyu"
                         )
