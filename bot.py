import discord
from discord.ext import commands
import random

TOKEN = MTQ2MjYzNzA1Mzg3MDA4MDE2NQ.GSzbkY.7qYRTfmUkFjFJ3qlRX2iNDgapZilTdgjz51H00

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="/", intents=intents)

TANKS = [
    "Angela", "Bruce Banner", "Captain America", "Doctor Strange", "Emma Frost", "Groot", "Magneto",
    "Peni Parker", "Rogue", "The Thing", "Thor", "Venom"
]

DPS = [
    "Black Panther", "Black Widow", "Blade", "Daredevil", "Hawkeye", "Hela", "Human Torch",
    "Iron Fist", "Iron Man", "Magik", "Mister Fantastic", "Moon Knight",
    "Namor", "Phoenix", "Psylocke", "Scarlet Witch", "Spider Man",
    "Squirrel Girl" "Star Lord", "Storm", "The Punisher",
    "Winter Soldier", "Wolverine"
]

HEALERS = [
    "Adam Warlock", "Cloak and Dagger", "Gambit", "Invisible Woman",
    "Jeff the Land Shark", "Loki", "Luna Snow", "Mantis", "Rocket Raccoon", "Ultron"
]

ALL_CHARACTERS = TANKS + DPS + HEALERS

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def randomtank(ctx):
    await ctx.send(random.choice(TANKS))


@bot.command()
async def randomdps(ctx):
    await ctx.send(random.choice(DPS))


@bot.command()
async def randomhealer(ctx):
    await ctx.send(random.choice(HEALERS))


@bot.command()
async def random(ctx):
    await ctx.send(random.choice(ALL_CHARACTERS))


bot.run(TOKEN)