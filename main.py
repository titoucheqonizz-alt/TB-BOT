import discord
from discord.ext import commands
import os, random

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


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

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    content = message.content.lower().strip()
    if bot.user in message.mentions:
        await message.channel.send("أنا TB-BOT 🤖 اسقسي سؤال أو اكتب سلام، مساعدة، شكون انت.")
        return
    for keyword, answers in responses.items():
        if keyword in content:
            await message.channel.send(random.choice(answers))
            break
    else:
        if content.startswith("!tb"):
            await message.channel.send("أنا TB-BOT 🤖. اكتب: !tb سلام / !tb مساعدة / !tb شكون انت")
    await bot.process_commands(message)

@bot.command(name="tb")
async def tb_command(ctx, *, question="مساعدة"):
    question = question.lower().strip()
    for keyword, answers in responses.items():
        if keyword in question:
            await ctx.send(random.choice(answers))
            return
    await ctx.send("ما فهمتش السؤال بعد 🤔 جرّب: سلام، كيف حالك، شكون انت، مساعدة.")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)} ms")
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(
        member.guild.text_channels,
        name="👋・welcome"
    )

    if channel:
        embed = discord.Embed(
            title="👋 Welcome to TIGER BLOOD _ Esports!",
            description=(
                f"Welcome {member.mention}!\n"
                "❤️ We're happy to have you here!\n"
                "📜 Please read #rules.\n"
                "🎮 Enjoy your stay!"
            ),
            color=0xFFD700
        )

        await channel.send(embed=embed)
bot.run(TOKEN)
