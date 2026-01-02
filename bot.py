import os
from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()  # Load variables from .env

TOKEN = os.environ['DISCORD_TOKEN']
SEIF_ID = int(os.environ['SEIF_ID'])  # convert string to integer

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def congrats(ctx):
    seif = ctx.guild.get_member(SEIF_ID)
    if seif:
        await ctx.send(f"Congrats! Sir {seif.mention}")
    else:
        await ctx.send("Seif not found in this server.")

bot.run(TOKEN)
