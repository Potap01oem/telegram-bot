import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

TOKEN = "8657468207:AAFun8CTLczMfXZNWGWNttJHKwQGhfi52vs"

bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()

@dp.message()
async def check_instagram_links(message: Message):
    if message.text and "instagram.com" in message.text:
        new_text = message.text.replace("instagram.com", "kkinstagram.com")
        await message.reply(new_text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())