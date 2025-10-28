from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from keyboard.default_keyboard import main_two, stop_menu, main_keyboard, orqa, suyq_menu, suyq_2_menu, orka, ora, \
    bbq_menu, bbq_2_menu, orkd

router = Router()
bor = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-17_19-53-44.jpg?updatedAt=1760712687759"
ov = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-18_13-57-47.jpg?updatedAt=1760777847901"
mas = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRbl7dYWe8JlbfOOCeD9OCH0pzZTjVYARXidw&s"
ma = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS9Hx8GDP0kjBcbafF5-tKCoo54-pRktFTAX_OKEV7jbG4C8_xJj566h8dyuDuQErcDVZM&usqp=CAU"
la = "https://cdn-uz.kursiv.media/wp-content/uploads/2025/08/photo_2025-08-15_16-15-10.jpg"
osh = "https://arbuz.com/wp-content/uploads/2009/07/Uzbek-Plov.jpg"
nor = "https://thumbs.dreamstime.com/b/uzbek-national-food-norin-traditional-fabric-adras-uzbekistan-most-tasty-central-asia-42176652.jpg"
qoz = "https://www.gazeta.uz/media/img/2018/02/JdTz6F15193902819768_b.jpg"
jiz = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQNAeIHwxunrIk-nTZARmRAxH0mTFSo5EvvYg&s"
nat = "https://zira.uz/wp-content/uploads/2018/07/nohat-shorak-1.jpg"
lag_u = "https://cdn-uz.kursiv.media/wp-content/uploads/2025/08/photo_2025-08-15_16-15-10.jpg"
qozin = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS2vBgf8EtbcNof8iBRIYWO5JiL3b65WRy-Gw&s"
stek = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTzsa-Nya-pUM0rYDpPrS2RynPEU7l1k_UsSg4MkaDt5u2bDeeE_63Ris-0AYAKvovTqn0&usqp=CAU"
cat = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTZ98CwVjjEE1AcDrk5MWxkFO4sk32I3HVwWhn-bhxxkZJd0iCIdenEg1WGb4Zafp8Erqo&usqp=CAU"
chiken = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTjhK9cpdPC5NAVWWKteiNPFToBzDGoHqlJ9g&s"
combi = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSnunxXCEXWAkHL8ovSgUio4pit4neU0uXprg&s"
assarted ="https://media.istockphoto.com/id/1329496904/photo/grilled-assorted-meat-platter-with-potato-wedges-and-sauces.jpg?s=612x612&w=0&k=20&c=NgyWtoc5fMBUZwTX4rFNag29hY4X7SosxZBlExPq46o="
big = "https://www.foodandwine.com/thmb/CqyQH1MrXLynH3iZ0PEEfZ4Ki6Q=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/steak-au-poivre-red-wine-pan-sauce-hero-01-FT-RECIPE1222-c9e1da15f33f4076986b6ce37ae5bbb0.jpg"

class OrderState(StatesGroup):
    quantity = State()

@router.message(F.text == "Combi BBQ set"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=combi,
        reply_markup=orkd(),
        caption="""Combi BBQ set

mol, qo'y va tovuq go'shtlari, pomidor, ko'katlar

Narxi: 299 000 Сум"""
                         )

    await state.update_data(product="Combi BBQ set", price=299000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "Assarted BBQ set"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=assarted,
        reply_markup=orkd(),
        caption="""Assarted BBQ set

mol, qo'y va tovuq go'shtlari, qo'ziqorin, pomidor, ko'katlar

Narxi: 550 000 Сум"""
                         )

    await state.update_data(product="Assarted BBQ set", price=550000)
    await message.answer("Miqdorini tanlang yoki kiriting (1–10):")
    await state.set_state(OrderState.quantity)




@router.message(F.text == "big steak set"  )
async def start_message(message: types.Message, state: FSMContext):
    await message.answer_photo(
        photo=big,
        reply_markup=orkd(),
        caption="""big steak set

karoshka, mol, tovuq va qo'y go'shti, pomidor, xamir, qalampir, piyoz,

Narxi: 110 000 so'm"""
                         )

    await state.update_data(product="big steak set", price=110000)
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

@router.message(F.text == "🏠 Bosh menyu")
async def start_message(message: types.Message):
    await message.answer(reply_markup=main_keyboard(),
                         text="🏠 Bosh menyu"
                         )
