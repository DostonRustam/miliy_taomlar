from aiogram import Bot, Dispatcher, types
import asyncio
from aiogram.fsm.storage.memory import MemoryStorage
from handler import setup_message_router
import logging


API_TOKEN = "8235004628:AAEmSEAqen1n1s_mw8-K5dqIG6ubget8Q7w"
bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)
logging.basicConfig(level=logging.INFO)


async def on_start_up(dispatcher: Dispatcher):
    logging.info(msg="Bot ishga tushdi")
    await bot.send_message(chat_id="8128308787", text="Bot ishga tushdi")


async def main():
    dp.startup.register(on_start_up)

    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
