from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboard.default_keyboard import main_two, stop_menu, main_keyboard, orqa, suyq_menu, suyq_2_menu, orka, ora, \
    okl, dieta_menu

router = Router()

tovuqli_kabob = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQaRihmIlO6B5YKWGOqWBX8WYkoO-mpkmQx9g&s"
jaz_kabob = "https://food-recipes.org.ua/sites/default/files/styles/636x636/public/recipes/beefsteak-potatoes.webp?itok=CNpbLkfW"

class OrderState(StatesGroup):
    quantity = State()

@router.message(F.text == "tovuq sho'rva"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=tovuqli_kabob,
        reply_markup=okl(),
        caption="""tovuq sho'rva

tovuq, piyoz, kartoshka, xamir, sabzi

Narxi: 25 000 Сум"""
                         )

    await state.update_data(product="tovuq sho'rva", price=25000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "beefsteak"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=jaz_kabob,
        reply_markup=okl(),
        caption="""beefsteak

puyre, makaron, grechka, qayla, tuxum, katlet(mol go'shtidan)

Narxi: 27 000 Сум"""
                         )

    await state.update_data(product="beefsteak", price=27000)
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
