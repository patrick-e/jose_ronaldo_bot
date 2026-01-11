import asyncio
import discord
import io
from discord.ext import commands
from src.addapter.message import Message
from src.addapter.manager import Points, People
from src.core.settings.config import DISCORD_TOKEN


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='/', intents=intents)


async def load_extensions():
    await bot.load_extension('src.addapter.message')


async def main():
    async with bot:
        await load_extensions()
        await bot.start(DISCORD_TOKEN)

@bot.event
async def on_ready():
    server = discord.Object(id=1248626851773939822)
    bot.tree.copy_global_to(guild=server)
    await bot.tree.sync(guild=server)
    print(f'We have logged in as {bot.user}')

if __name__ == "__main__":
    asyncio.run(main())

# build callables that are executed at runtime (use message.author.id)
# command_handlers = {
#     "/rank_here": lambda author: Message(author.id).rank(),
#     "/ask_points": lambda author: Message(author.id).ask_points(),
#     "/graphic": lambda author: Message(author.id).graphic(),
# }

# manager_handlers = {
#     "/add_points": lambda author, client_mention: Points(author.id).add_points(client_mention,1),
#     "/remove_points": lambda author: Points(author.id).remove_points(1),
#     "/add_person": lambda author: People(author.id).add_person(),
#     "/remove_person": lambda author: People(author.id).remove_person(),
#     "/hi": lambda author: Points(author.id).hi(),
# }

# print(f"###########################\n{DISCORD_TOKEN}\n###########################")

# @client.event
# async def on_ready():
#     print(f'We have logged in as {client.user}')

# @client.event
# async def on_message(message):
#     if message.author == client.user:
#         return

#     # if message.content in command_handlers:
#     #     response = command_handlers[message.content](message.author)
#     #     await message.channel.send(response)

#     # if isinstance(response, io.BytesIO):
#     #     await message.channel.send(
#     #         content="Gráfico gerado:",
#     #         file=discord.File(fp=response, filename="grafico.png")
#     #     )
#     #     return  # ⛔ impede cair no send abaixo

#     # if message.content in manager_handlers:
#     #     response = manager_handlers[message.content](message.author)
#     #     await message.channel.send(response)

# # use the bot token from config
# client.run(DISCORD_TOKEN)