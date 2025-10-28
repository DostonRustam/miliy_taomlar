from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_two():
    button = KeyboardButton(text="🌐 Tilni o'zgartirish")
    button2 = KeyboardButton(text="↪ Orqaga")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2]
        ],
    resize_keyboard = True
    )
    return rkm


def main_keyboard():
    button = KeyboardButton(text="🛍 Buyurtma berish")
    button2 = KeyboardButton(text="📦 Buyurtmalarim")
    button3 = KeyboardButton(text="⚙️ Sozlamalar")
    button5 = KeyboardButton(text="ℹ️ Biz haqimizda")
    button6 = KeyboardButton(text="✍️ Fikr qoldirish")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2, button3],
            [button5, button6],
        ],
    resize_keyboard = True
    )
    return rkm



def filil_menu():
    button = KeyboardButton(text="🥣birinchisiga (suyuq ovaqat)")
    button1 = KeyboardButton(text="🍛ikkinchisiga (assortiment)")
    button2 = KeyboardButton(text="🥩BBQ meals (avarage)")
    button3 = KeyboardButton(text="🍖BBQ meals (big)")
    button4 = KeyboardButton(text="🍗Kabob")
    button5 = KeyboardButton(text="🥗dieta ovqatlar")
    button6 = KeyboardButton(text="🍮ichimliklar")
    button7 = KeyboardButton(text="🍰desert")
    button9 = KeyboardButton(text="↩️Ortga")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button7, button1],
            [button4, button3],
            [button6, button5],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def suyq_menu():
    button = KeyboardButton(text="mampar")
    button1 = KeyboardButton(text="sho'rva (mol go'shtidan)")
    button2 = KeyboardButton(text="mastava")
    button3 = KeyboardButton(text="Dumplings")
    button4 = KeyboardButton(text="uyg'urcha lag'mon")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1, button3],
            [button4],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm

def suyq_2_menu():
    button = KeyboardButton(text="osh")
    button1 = KeyboardButton(text="norin")
    button2 = KeyboardButton(text="qozon kabob")
    button3 = KeyboardButton(text="jiz (300 gr)")
    button4 = KeyboardButton(text="no'xot sho'rak")
    button5 = KeyboardButton(text="qovurma lag'mon")
    button9 = KeyboardButton(text="Ortga 🔚" )
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1, button3],
            [button4, button5],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def bbq_menu():
    button = KeyboardButton(text="steak set")
    button1 = KeyboardButton(text="catfish chicken")
    button2 = KeyboardButton(text="tovuq va kartoshka fri set")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def bbq_2_menu():
    button = KeyboardButton(text="Combi BBQ set")
    button1 = KeyboardButton(text="Assarted BBQ set")
    button2 = KeyboardButton(text="big steak set")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def kabob_menu():
    button = KeyboardButton(text="tovuqli kabob")
    button1 = KeyboardButton(text="jaz kabob")
    button2 = KeyboardButton(text="qiymalik kabob")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def dieta_menu():
    button = KeyboardButton(text="tovuq sho'rva")
    button1 = KeyboardButton(text="beefsteak")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button1],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def suv_menu():
    button = KeyboardButton(text="suv")
    button1 = KeyboardButton(text="coffee expresso")
    button2 = KeyboardButton(text="coffee")
    button3 = KeyboardButton(text="limon choy")
    button4 = KeyboardButton(text="ko'k choy")
    button5 = KeyboardButton(text="qora choy")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1, button3],
            [button4, button5],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm


def muz_menu():
    button = KeyboardButton(text="muzqaymoq set")
    button1 = KeyboardButton(text="muzqaymoq")
    button2 = KeyboardButton(text="giloslik to'rt")
    button3 = KeyboardButton(text="chocolate to'rt")
    button4 = KeyboardButton(text="qulubnaylik to'rt")
    button9 = KeyboardButton(text="Ortga 🔚")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2],
            [button1, button3],
            [button4],
            [button8, button9],
        ],
    resize_keyboard = True
    )
    return rkm



def orqa():
    button9 = KeyboardButton(text="🔚 Ortga")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm

def orka():
    button9 = KeyboardButton(text="🔚 Ortka ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm


def ora():
    button9 = KeyboardButton(text="🔚 ortka ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm


def ordh():
    button9 = KeyboardButton(text="🔚 ortka ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm


def orkd():
    button9 = KeyboardButton(text="🔚ortka ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm

def orkl():
    button9 = KeyboardButton(text="🔚ortqa ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm


def okl():
    button9 = KeyboardButton(text="◀ortqa ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm

def ojl():
    button9 = KeyboardButton(text="ortga ↪ ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm


def opl():
    button9 = KeyboardButton(text="ortga ")
    button8 = KeyboardButton(text="🏠 Bosh menyu")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button8, button9]
        ],
    resize_keyboard = True
    )
    return rkm



# til -----------------------------------------------------------------------------------------------------

def stop_menu():
    button = KeyboardButton(text="🇺🇿 O'zbekcha")
    button2 = KeyboardButton(text="🇷🇺 Русский")
    button3 = KeyboardButton(text="🇺🇸 English")
    button1 = KeyboardButton(text="⬅️ Orqaga")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button],
            [button2, button3],
            [button1]
        ],
    resize_keyboard = True
    )
    return rkm



# ---------------------------------------------------------------------------------------------------------------