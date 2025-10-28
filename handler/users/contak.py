from aiogram import types, Router, F
from aiogram.filters import Command

from handler.users.filiallar import evos_logo
from keyboard.default_keyboard import main_keyboard

router = Router()
evos = "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/11/0b/61/ac/rayhon-milliyy-taomlar.jpg?w=900&h=500&s=1"

@router.message(F.text == "ℹ️ Biz haqimizda")
async def start_message(message: types.Message):
    await message.answer_photo(
        photo=evos,
        caption=(
        """
        :

🚗 Rayhon Milliy Taomlar – Ta’m dunyosidagi eng ishonchli motor!

Bizning oshxonamiz — bu sifat, tezlik va an’anaviy mazani birlashtirgan “motor”!
Har bir taom – yoqilg‘isi toza, ta’mi esa yuragingizni haydovchi kuch! 💨

🍛 Palov — klassik “dvigatel”imiz,
🥟 Somsa — yo‘lda energiya beruvchi “yoqilg‘i”,
🥗 Salatlar — sovutuvchi “radiator” kabi,
🍢 Shashlik va lag‘mon esa – kuch va lazzatni ta’minlovchi “turbina”!

Biz bilan ta’m safariga chiqing —
Rayhon Milliy Taomlar sizni lazzat manziliga olib boradi! 🏁🇺🇿

"""


        )
    )
    latitude = 41.302189
    longitude = 69.248879
    await message.answer_location(latitude, longitude)





