"""
Simple Telegram Welcome Bot
When a new user joins a group, the bot sends a welcome message.

Install:
    pip install aiogram

Setup:
    1. Replace BOT_TOKEN with your bot's token
    2. Replace GROUP_USERNAME with your group's username (without the @)
    3. Add the bot as ADMIN in your group
    4. In @BotFather → Bot Settings → Group Privacy → Turn OFF (Disable)

That's it! Run the script and it works.
"""

import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties

BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

ALLOWED_USERNAME = "GROUP_USERNAME"

bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

@dp.message(lambda m: m.new_chat_members)
async def welcome(message: Message):
    # Normalize username (remove @ and make lowercase)
    chat_username = (message.chat.username or "").lower().lstrip("@")
    allowed = ALLOWED_USERNAME.lower().lstrip("@")
    
    if chat_username != allowed:
        return

    welcomes = []
    for user in message.new_chat_members:
        name = f'<a href="tg://user?id={user.id}">{user.full_name}</a>'
        welcomes.append(f"Welcome <b>{name}</b>!")

    await message.reply(f"{' '.join(welcomes)}\n\nGlad to have you here 😊")

async def main():
    print(f"Welcome bot is running for group @{ALLOWED_USERNAME}")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())