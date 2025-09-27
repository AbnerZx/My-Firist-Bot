import os
import discord
from discord import app_commands

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

@client.event
async def on_ready():
    print(f'Bot logado como {client.user}')
    await tree.sync()
    print('Comandos sincronizados com sucesso!')

@tree.command(name="roupa", description="Formata seu texto com ``` no início e no fim.")
async def formatar_roupa(interaction: discord.Interaction, texto: str):
    texto_formatado = f"```{texto}```"
    await interaction.response.send_message(texto_formatado)

# Pegando token do ambiente
TOKEN = os.getenv("DISCORD_TOKEN")

client.run(TOKEN)