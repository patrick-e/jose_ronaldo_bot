import asyncio
import pandas as pd
from src.port.Imessage import Message as IMessage
from src.core.database.database import Database
from src.addapter.graphic import Graphic
from discord.ext import commands
from discord import app_commands
import discord

bot = commands.Bot(command_prefix='/', intents=discord.Intents.all())
tree = bot.tree


class Message(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name='rank_here', description='Mostra o rank dos usuários')
    async def rank(self, interaction: discord.Interaction) -> None:
        try:
            await interaction.response.defer()
            points = Database.get_top_users()
            await interaction.followup.send(f"Rank atual: {points}")
        except Exception as e:
            await interaction.followup.send(f"Erro ao obter o rank: {str(e)}")
        
    @app_commands.command(name='ask_points', description='Mostra os pontos atuais')
    async def ask_points(self, interaction: discord.Interaction) -> None:
        try:
            await interaction.response.defer()
            user_id = interaction.user.id
            points = Database.get_points(user_id)
            await interaction.followup.send(f"Seus pontos atuais: {points}")
        except Exception as e:
            await interaction.followup.send(f"Erro ao obter pontos: {str(e)}")
      
    @app_commands.command(name='graphic', description='Gera um gráfico de pontos ao longo do tempo')
    async def graphic(self, interaction: discord.Interaction) -> None:
        try:
            await interaction.response.defer()
            data = Database.get_all_users()

            if not data:
                await interaction.followup.send("Nenhum dado encontrado.")
                return
                
            df = pd.DataFrame(
                data,
                columns=["user_id", "points", "last_updated"],
            )

            graphic = Graphic()
            buffer = graphic.plot_graph(
                value=df["points"].tolist(),
                dates=df["last_updated"].tolist(),
            )
            
            await interaction.followup.send(
                content="Gráfico gerado:",
                file=discord.File(fp=buffer, filename="grafico.png")
            )

        except Exception as e:
            await interaction.followup.send(f"Erro ao gerar gráfico: {str(e)}")


async def setup(bot):
    await bot.add_cog(Message(bot))