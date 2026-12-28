
import discord
from discord.ext import commands
import os
import random
import aiohttp
import io

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

WELCOME_CHANNEL = "👋・welcome"

WELCOME_IMAGE = "https://cdn.discordapp.com/attachments/1586460081476604077/1587159505991634974/Tiger_Blood__.png"

responses = {
    "سلام": ["وعليكم السلام! 🤖", "أهلا بيك! واش نقدر نعاونك؟", "مرحبا بيك 👋"],
    "مرحبا": ["مرحبا! 🤖", "أهلا وسهلا!", "نورت السيرفر 👋"],
    "كيف حالك": ["لاباس الحمد لله 😄 وانت؟", "أنا بوت، بصح راني خدام مليح 🤖"],
    "شكون انت": ["أنا TB-BOT 🤖، بوت مساعد في السيرفر."],
    "اسمك": ["اسمي TB-BOT 🤖"],
    "شكرا": ["العفو ❤️", "لا شكر على واجب!"],
    "باي": ["باي 👋 نشوفوك من بعد!"],
    "مساعدة": ["تقدر تسقسي على السلام، اسمي، كيف حالي، أو تكتب !help للأوامر."],
    "واش تقدر": ["نقدر نرد على أسئلة وكلمات شائعة، ونزيدو نبرمجولي ردود أخرى!"]
}

async def send_welcome(member, channel):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(WELCOME_IMAGE) as response:
                if response.status != 200:
                    print(f"Image download failed: {response.status}")
                    await channel.send(f"🐅 Welcome {member.mention} to TIGER BLOOD ESPORTS!")
                    return

                image_data = await response.read()

        image_file = discord.File(
            io.BytesIO(image_data),
            filename="Tiger_Blood.png"
        )

        await channel.send(
            content=(
                f"🐅 **WELCOME TO TIGER BLOOD ESPORTS!**\n"
                f"🔥 Welcome {member.mention}!\n"
                "❤️ We're happy to have you here!\n"
                "📜 Please read #rules.\n"
                "🎮 Enjoy your stay!\n"
                "**TB | TIGER BLOOD**"
            ),
            file=image_file
        )

        print("WELCOME IMAGE SENT!")

    except Exception as error:
        print(f"Welcome error: {error}")

@bot.event
async def on_ready():
    print(f"TB-BOT online: {bot.user}")

@bot.event
async def on_member_join(member):
    print(f"NEW MEMBER JOINED: {member.name}")

    channel = discord.utils.find(
        lambda c: "welcome" in c.name.lower(),
        member.guild.text_channels
    )

    if channel:
        await send_welcome(member, channel)
    else:
        print("WELCOME CHANNEL NOT FOUND!")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.lower().strip()

    if bot.user in message.mentions:
        await message.channel.send(
            "أنا TB-BOT 🤖 اسقسي سؤال أو اكتب سلام، مساعدة، شكون انت."
        )
        await bot.process_commands(message)
        return

    for keyword, answers in responses.items():
        if keyword in content:
            await message.channel.send(random.choice(answers))
            break
    else:
        if content.startswith("!tb"):
            await message.channel.send(
                "أنا TB-BOT 🤖. اكتب: !tb سلام / !tb مساعدة / !tb شكون انت"
            )

    await bot.process_commands(message)

@bot.command(name="tb")
async def tb_command(ctx, *, question="مساعدة"):
    question = question.lower().strip()

    for keyword, answers in responses.items():
        if keyword in question:
            await ctx.send(random.choice(answers))
            return

    await ctx.send(
        "ما فهمتش السؤال بعد 🤔 جرّب: سلام، كيف حالك، شكون انت، مساعدة."
    )

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)} ms")

@bot.command()
async def welcome(ctx):
    channel = discord.utils.find(
        lambda c: "welcome" in c.name.lower(),
        ctx.guild.text_channels
    )

    if channel:
        await send_welcome(ctx.author, channel)
        await ctx.send("🐅 Welcome image test sent!")
    else:
        await ctx.send("ما لقيتش قناة الترحيب!")

bot.run(TOKEN)
