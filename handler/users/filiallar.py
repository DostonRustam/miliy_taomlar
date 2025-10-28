from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_two, main_keyboard, stop_menu

router = Router()
evos_logo1 = "https://ik.imagekit.io/b7mufga3n/photo_2025-10-07_16-16-01.jpg?updatedAt=1759835675499"
evos_logo = "https://ik.imagekit.io/b7mufga3n/photo_2025-10-07_16-30-51.jpg?updatedAt=1759836315568"
evos_loc = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-08_20-22-20.jpg?updatedAt=1759936815785"
evos_lok = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-08_20-46-54.jpg?updatedAt=1759938318471"
evos_lkk = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-08_20-52-09.jpg?updatedAt=1759938606403"
evos_lll = "https://ik.imagekit.io/mchqdqw79/photo_2025-10-08_20-54-53.jpg?updatedAt=1759938752836"
evos_kkk ="https://ik.imagekit.io/mchqdqw79/photo_2021-07-16_01-23-53.jpg?updatedAt=1759938986462"

@router.message(F.text == "📍 Fililallar")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo,
                               reply_markup=main_two(),
                               caption="""EVOS - O'zbekistondagi eng yirik fastfud kompaniyasi. Ayni paytda 49 ta chakana savdo shoxobchasi va zamonaviy diversifikatsiyalangan ishlab chiqarish ochiq.

Kompaniya xodimlari birgalikda rivojlanib, kundan -kunga o'sib borayotgan katta oila. EVOS har kuni kengayib bormoqda, bugungi kunda bizda bir yarim mingdan ortiq odam bor. Bizning jamoamizga a'zo bo'ling, EVOS oilasiga xush kelibsiz!""",
                            )


@router.message(F.text == "Toshkent sh.")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo,
                               reply_markup=filil_menu(),
                               caption="""EVOS - O'zbekistondagi eng yirik fastfud kompaniyasi. Ayni paytda 49 ta chakana savdo shoxobchasi va zamonaviy diversifikatsiyalangan ishlab chiqarish ochiq.

Kompaniya xodimlari birgalikda rivojlanib, kundan -kunga o'sib borayotgan katta oila. EVOS har kuni kengayib bormoqda, bugungi kunda bizda bir yarim mingdan ortiq odam bor. Bizning jamoamizga a'zo bo'ling, EVOS oilasiga xush kelibsiz!""",
                            )



@router.message(F.text == "⬅️ Ortga")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo1,
                                  reply_markup=main_keyboard())

@router.message(F.text == "⬅️ Орқага")
async def start_message(message: types.Message):
    await message.answer(text="Siz ortga qaytingiz",
                                  reply_markup=main_two())


@router.message(F.text == "Ortga↩️")
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo,
        text="""EVOS - O'zbekistondagi eng yirik fastfud kompaniyasi. Ayni paytda 49 ta chakana savdo shoxobchasi va zamonaviy diversifikatsiyalangan ishlab chiqarish ochiq.

Kompaniya xodimlari birgalikda rivojlanib, kundan -kunga o'sib borayotgan katta oila. EVOS har kuni kengayib bormoqda, bugungi kunda bizda bir yarim mingdan ortiq odam bor. Bizning jamoamizga a'zo bo'ling, EVOS oilasiga xush kelibsiz!""",
                                  reply_markup=main_two())


@router.message(F.text == "☕️ Yaqin filiallarni ko'rsatish")
async def start_message(message: types.Message):
    await message.answer(text="""Энг яқин филиални топиш учун жойлашувингизни юборинг""",
                                  reply_markup=stop_menu())








@router.message(F.text == "🏢 Bosh ofis")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos_loc,
        caption=(
            "Manzil: Furqat ko'chasi 175, 1-kirish, 4-qavat.\n"
            "Mo'ljal: MAKRO THE TOWER\n\n"
            "Kontakt: +998712031212"
        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)


@router.message(F.text == "📍 Samarqand Darvoza")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos_lok,
        caption=(
            """Filial: "Samarqand Darvoza"

Manzil: Qoratosh, 5A"""
        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)


@router.message(F.text == "📍 Oloy bozori")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos_lkk,
        caption=(
            """Filial: Oloy bozori

Manzil: Amir Temur prospekti, 42

Kontakt: +998 71 203 12 12"""
        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)


@router.message(F.text == "📍 Malika")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos_lll,
        caption=(
            """Filial: Malika

Manzil: Bog'iravon, 29

Kontakt: +998 71 203 12 12"""
        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)


@router.message(F.text == "📍 Yahyo G'ulomov, 94")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos_kkk,
        caption=(
        """Filial: Yahyo G'ulomov ko'chasi, 94

Manzil: Yahyo G'ulomov ko'chasi, 94

Kontak: +998 71 203 12 12"""
        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)



