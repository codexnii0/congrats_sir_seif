import os
from dotenv import load_dotenv
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

load_dotenv()  # Only needed for TOKEN

TOKEN = os.environ['DISCORD_TOKEN']

# Two users for mutual ping
USER_ID_1 = 658948178304827426  # replace with first user's ID
USER_ID_2 = 939998850897285181  # replace with second user's ID

GENERAL_CHANNEL_ID = 897062230888169516  # replace with your #general channel ID

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def ily(ctx):
    # Delete the command message
    try:
        await ctx.message.delete()
    except discord.Forbidden:
        # Bot doesn't have permission to delete messages
        pass

    # Get the users
    user1 = ctx.guild.get_member(USER_ID_1)
    user2 = ctx.guild.get_member(USER_ID_2)

    # Get general channel
    general_channel = bot.get_channel(GENERAL_CHANNEL_ID)

    # Decide who to ping
    if ctx.author.id == USER_ID_1:
        target = user2
        if target and general_channel:
            await general_channel.send(
                f"I love you boss hehe {target.mention} - from ur bb {ctx.author.mention} :>>"
                    )
        else:
            await ctx.send("wala bebe mo dito boss hehe")
    elif ctx.author.id == USER_ID_2:
        target = user1
        if target and general_channel:
            await general_channel.send(
                f"I love you boss hehe {target.mention} - from ur bb {ctx.author.mention} :>>"
                    )
        else:
            await ctx.send("wala bebe mo dito boss hehe")
    else:
        # Third-wheel message also goes to #general
        if general_channel:
            await general_channel.send(
                f"bawal po muna third-wheel {ctx.author.mention} hehe"
                )
        else:
            await ctx.send(
                f"bawal po muna third-wheel {ctx.author.mention} hehe"
                )



# Flask server for 24/7 uptime
app = Flask('')


@app.route('/')
def home():
    return "Bot is alive!"


def run():
    app.run(host='0.0.0.0', port=5000)


t = Thread(target=run)
t.start()

bot.run(TOKEN)
