import asyncio

from aiogram import Bot, Dispatcher, types

from aiogram.filters import Command



API_TOKEN = "8881835549:AAHoR2Njde50wcFRTVIUwrITi8GfRLYL0yE"



bot = Bot(token=API_TOKEN)

dp = Dispatcher()



@dp.message(Command("start"))

async def start_handler(message: types.Message):

    await message.answer("Salom! Bot ishlayapti.")



async def main():

    await dp.start_polling(bot)



if __name__ == "__main__":

    asyncio.run(main())
