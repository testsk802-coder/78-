import discord
from discord import app_commands
import os

TOKEN = os.getenv("TOKEN")

# WICHTIG: Channel ID hier eintragen oder per /setkanal im Discord setzen
TARGET_CHANNEL_ID = None

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot ist online als {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"✅ {len(synced)} Slash Commands synchronisiert")
    except Exception as e:
        print(f"Fehler: {e}")

@bot.tree.command(name="setkanal", description="Kanal für Standortnachrichten setzen")
@app_commands.describe(kanal="Wähle den Kanal")
async def setkanal(interaction: discord.Interaction, kanal: discord.TextChannel):
    global TARGET_CHANNEL_ID
    TARGET_CHANNEL_ID = kanal.id
    await interaction.response.send_message(
        f"✅ Standortnachrichten werden in {kanal.mention} gesendet!",
        ephemeral=True
    )

@bot.tree.command(name="status", description="Bot-Status anzeigen")
async def status(interaction: discord.Interaction):
    channel = bot.get_channel(TARGET_CHANNEL_ID) if TARGET_CHANNEL_ID else None
    status_text = channel.mention if channel else "Nicht gesetzt"
    await interaction.response.send_message(
        f"✅ Bot online\n📡 Zielkanal: {status_text}",
        ephemeral=True
    )

@bot.tree.command(name="test", description="Test ob Bot funktioniert")
async def test(interaction: discord.Interaction):
    await interaction.response.send_message("✅ Bot funktioniert!")

bot.run(TOKEN)
