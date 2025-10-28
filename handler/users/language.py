# from aiogram import types, Router, F
# from keyboard.default_keyboard import main_keyboard,  til_menu, main_keyboard_ru, main_two, stop_menu, filil_menu, main_two_ru, stop_menu_ru, filil_menu_ru, til_menu_ru
# # from uz import start, about_company, contak, menu, new, filiallar
# # from ru import start_ru, about_ru, contak_ru, men_ru, new_ru, filial_ru
#
#
# router = Router()
#
#
# @router.message(F.text == "🇺🇿/🇷🇺 Til")
# async def start_message(message: types.Message):
#     await message.answer(text="Tilni o'zgartirish",
#                          reply_markup=til_menu())
#
#
# @router.message(F.text == "🇺🇿 O'zbekcha")
# async def start_message(message: types.Message):
#     await message.answer(text="Tilni o'zgartirish",
#                          reply_markup=main_keyboard())
#
#
# @router.message(F.text == "🇷🇺 Русский")
# async def start_message(message: types.Message):
#     await message.answer(text="Tilni o'zgartirish",
#                          reply_markup=main_keyboard_ru())
#
#     @router.message(F.text == "🇷🇺 Русский")
#     async def start_message(message: types.Message):
#         await message.answer(text="Tilni o'zgartirish",
#         reply_markup = main_keyboard_ru())
#
#
#
#
