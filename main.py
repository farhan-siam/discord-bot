from dis import disco

import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import random

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

assign_role = "dalal"

@bot.event
async def on_ready():
    print("ready to go my n")

@bot.event
async def on_member_join(member):
    await member.send(f"welcome to the server {member.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if "fuck" in message.content.lower():
        await message.channel.send(f"{message.author.mention} dont use that word, no freedom of speech allowed.")
    if "sex" in message.content.lower():
        await message.channel.send(f"{message.author.mention} er mayer shathe jeida kori?")
    if "huda" in message.content.lower():
        await message.channel.send(f"<@715885371509964861> hudar bhoda")
    if "masud" in message.content.lower():
        await message.channel.send(f"<@827083127331225600> mechanic masud madarchod")

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"hello {ctx.author.mention}!")

@bot.command()
async def assign(ctx, member: discord.Member,*,role: discord.Role):
    try:
        await member.add_roles(role)
        await ctx.send(f"{member.mention} is assigned to role {role.mention}")
    except discord.Forbidden:
        await ctx.send("i dont have permission to access that role")

@bot.command()
async def remove(ctx, member: discord.Member,*,role: discord.Role):
    try:
        await member.remove_roles(role)
        await ctx.send(f"{member.mention} is removed from the role {role.mention}")
    except discord.Forbidden:
        await ctx.send("i dont have permission to access that role")

@bot.command()
async def dm(ctx,*,msg):
    await ctx.author.send(f"Never gonna give you up\nnever gonna let you down\nnever gonna run around\nand desert you\n\n\n{msg}")

@bot.command()
async def coin(ctx):
    await ctx.send(random.choice(["heads", "no heads :-("]))

@bot.command()
async def dice(ctx):
    await ctx.send(random.choice(["1","2","3","4","5","sex"]))

@bot.command()
async def chod(ctx, member: discord.Member):
    message = "dalal tor mayre chudi boinre chudi maloyeshia aiya\nlash porjonto jel khadaili bideshe pataiya\ndalal mayrechudi"
    try:
        await member.send(message)
        await ctx.send(f"sent a dm to {member.mention}")
    except discord.Forbidden:
        await ctx.send(f"couldn send a dm to {member.mention}")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)