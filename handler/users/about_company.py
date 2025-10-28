from aiogram import types, Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from keyboard.default_keyboard import main_keyboard

router = Router()

class FeedbackState(StatesGroup):
    feedback = State()

@router.message(F.text == "✍️ Fikr qoldirish")
async def start_feedback(message: types.Message, state: FSMContext):
    await message.answer(
        """
        Buyurtma berish uchun asosiy menyudagi “Buyurtma” tugmasidan foydalaning.

Biz sizning fikr-mulohazalaringizni juda qadrlaymiz! Buyurtma berganingizdan so'ng, o'z fikr va mulohazalaringizni shu yerda qoldirishingiz mumkin
        """
    )

    await message.answer("✍️ Fikr qoldiring")
    await state.set_state(FeedbackState.feedback)

@router.message(FeedbackState.feedback)
async def receive_feedback(message: types.Message, state: FSMContext):
    user_feedback = message.text
    await message.answer(
        "✅ Fikringiz muvaffaqiyatli qabul qilindi!\n\n"
        f"📩 Siz yuborgan fikr:\n\"{user_feedback}\""
    )
    await state.clear()

@router.message(F.text == "⬅️ Orqaga")
async def back_to_menu(message: types.Message):
    await message.answer("🏠 Bosh menyu", reply_markup=main_keyboard())
