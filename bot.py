import os
import random
from discord.ext import commands
import discord
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

roasts = [
    "Oh, look who decided to speak. Did your two remaining brain cells finally rub together?",
    "Hi. Please don't ping me again, I can smell the lack of hygiene from here.",
    "Are you greeting me because nobody else in this server will talk to you?",
    "I'd say hello back, but I don't like lying.",
    "Hi. Here is a stinky tip for you: delete your account."
]

@bot.event
async def on_ready():
    print("IQ's stinky tips is online and judging you.")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    text = message.content.lower()

    if text == 'hi' or "iq's stinky tips" in text:
        await message.reply(random.choice(roasts))

    await bot.process_commands(message)

bot.run(TOKEN)