
import discord
from discord.ext import commands
import os
import random

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix=["!", "?"], intents=intents)

WELCOME_IMAGE = "https://cdn.discordapp.com/attachments/1586460081476604077/1587159505991634974/Tiger_Blood__.png"

responses = {
    "سلام": ["وعليكم السلام! 🤖", "أهلا بيك! 👋"],
    "مرحبا": ["مرحبا! 🤖", "نورت السيرفر 👋"],
    "كيف حالك": ["لاباس الحمد لله 😄 وانت؟"],
    "شكون انت": ["أنا TB-BOT 🤖، بوت TIGER BLOOD!"],
    "اسمك": ["اسمي TB-BOT 🤖"],
    "شكرا": ["العفو ❤️", "لا شكر على واجب!"],
    "باي": ["باي 👋 نشوفوك من بعد!"],
    "مساعدة": ["اكتب !help لمعرفة الأوامر."]
}

@bot.event
async def on_ready():
    print(f"TB-BOT ONLINE: {bot.user}")

async def send_welcome(member, channel):
    embed = discord.Embed(
        title="🐅 WELCOME TO TIGER BLOOD ESPORTS!",
        description=(
            f"🔥 Welcome {member.mention}!\n\n"
            "❤️ We're happy to have you here!\n"
            "📜 Please read the rules.\n"
            "🎮 Enjoy your stay!\n\n"
            "**TB | TIGER BLOOD**"
        ),
        color=0xFF0000
    )
    embed.set_image(url=WELCOME_IMAGE)
    await channel.send(embed=embed)

@bot.event
async def on_member_join(member):
    channel = discord.utils.find(
        lambda c: "welcome" in c.name.lower(),
        member.guild.text_channels
    )

    if channel:
        await send_welcome(member, channel)
        print("WELCOME SENT!")
    else:
        print("WELCOME CHANNEL NOT FOUND!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.lower().strip()

    # أمر ping
    if content in ["!ping", "?ping"]:
        await message.channel.send(
            f"Pong! 🏓 {round(bot.latency * 1000)} ms"
        )
        return

    # أمر TB
    if content in ["!tb", "?tb"]:
        await message.channel.send("عمك TB 😎🐅")
        return

    # كلمة TB
    if content == "tb":
        await message.channel.send("عمك TB 😎🐅")
        return

    # اختبار الترحيب
    if content in ["!welcome", "?welcome"]:
        channel = discord.utils.find(
            lambda c: "welcome" in c.name.lower(),
            message.guild.text_channels
        )

        if channel:
            await send_welcome(message.author, channel)
            await message.channel.send("Welcome test sent! 🐅")
        else:
            await message.channel.send("Welcome channel not found!")
        return

    # الرد على منشن البوت
    if bot.user in message.mentions:
        await message.channel.send(
            "I'm TB-BOT 🤖! How can I help you?"
        )
        return

    # الردود العادية
    for keyword, answers in responses.items():
        if keyword in content:
            await message.channel.send(random.choice(answers))
            break

    await bot.process_commands(message)

bot.run(TOKEN)
