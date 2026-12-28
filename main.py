
import discord
from discord.ext import commands
import os
import random

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

WELCOME_CHANNEL = "👋・welcome"

WELCOME_IMAGE = "https://cdn.discordapp.com/attachments/1586460081476604077/1587159505991634974/Tiger_Blood__.png?ex=6b33ecfa&is=6b329b7a&hm=d0e923996ca2f3186c01deb36badc05d06541e7a149ca69beeb08e001f9e06fa"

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
    embed = discord.Embed(
        title="🐅 WELCOME TO TIGER BLOOD ESPORTS!",
        description=(
            f"🔥 Welcome {member.mention}!\n\n"
            "❤️ We're happy to have you here!\n"
            "📜 Please read #rules.\n"
            "🎮 Enjoy your stay!\n\n"
            "**TB | TIGER BLOOD**"
        ),
        color=0xFF0000
    )
    embed.set_image(url=WELCOME_IMAGE)
    await channel.send(embed=embed)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.event
async def on_member_join(member):
    print(f"NEW MEMBER JOINED: {member.name}")

    channel = discord.utils.get(
        member.guild.text_channels,
        name=WELCOME_CHANNEL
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
    channel = discord.utils.get(
        ctx.guild.text_channels,
        name=WELCOME_CHANNEL
    )

    if channel:
        await send_welcome(ctx.author, channel)
        await ctx.send("تم إرسال صورة الترحيب! 🐅")
    else:
        await ctx.send("ما لقيتش قناة الترحيب!")

bot.run(TOKEN)
