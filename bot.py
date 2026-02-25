import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message

TOKEN = "8657468207:AAFun8CTLczMfXZNWGWNttJHKwQGhfi52vs"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def check_instagram_links(message: Message):
    if message.text and "instagram.com" in message.text:
        new_text = message.text.replace("instagram.com", "kkinstagram.com")
        
        # Отправляем новую ссылку
        await message.answer(new_text)
        
        # Удаляем оригинальное сообщение
        await message.delete()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
