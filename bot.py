import discord
from discord import app_commands
from discord.ext import commands
import os

# ============================================
# TOKEN - HIER EINTRAGEN
# ============================================
# Option A: Direkt im Code (für Testing)
TOKEN = "MTU4NDI3MTczNDMwMTc5NDMzNw.GxO-bz.XWgAgQNOtIDYrYo6uUpH2USxklFaASdB8pSKRk"

# Option B: Aus Railway Variable (für Produktion)
# TOKEN = os.getenv("TOKEN")

# ============================================

# Token prüfen
if not TOKEN or TOKEN == "HIER_DEIN_TOKEN_EINTRAGEN":
    print("❌ FEHLER: Bitte echten Bot-Token eintragen!")
    print("   Gehe zu: https://discord.com/developers/applications")
    print("   Dann: Bot → Token → Reset Token")
    exit(1)

# Token-Format prüfen
if TOKEN.count(".") < 2:
    print("❌ FEHLER: Token sieht nicht korrekt aus!")
    print(f"   Dein Token hat {TOKEN.count('.')} Punkte (sollte 2 haben)")
    print(f"   Token-Anfang: {TOKEN[:20]}...")
    exit(1)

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
        print(f"Fehler beim Sync: {e}")

@bot.tree.command(name="test", description="Test ob Bot funktioniert")
async def test(interaction: discord.Interaction):
    await interaction.response.send_message("✅ Bot funktioniert!")

@bot.tree.command(name="status", description="Bot-Status anzeigen")
async def status(interaction: discord.Interaction):
    if TARGET_CHANNEL_ID:
        channel = bot.get_channel(TARGET_CHANNEL_ID)
        status_text = f"<#{TARGET_CHANNEL_ID}>" if channel else "Unbekannt"
    else:
        status_text = "Nicht gesetzt (nutze /setkanal)"
    await interaction.response.send_message(
        f"✅ Bot ist online\n📡 Zielkanal: {status_text}",
        ephemeral=True
    )

@bot.tree.command(name="setkanal", description="Kanal für Standortnachrichten setzen")
@app_commands.describe(kanal="Wähle den Kanal")
async def setkanal(interaction: discord.Interaction, kanal: discord.TextChannel):
    global TARGET_CHANNEL_ID
    TARGET_CHANNEL_ID = kanal.id
    await interaction.response.send_message(
        f"✅ Standortnachrichten werden in {kanal.mention} gesendet!",
        ephemeral=True
    )

bot.run(TOKEN)
