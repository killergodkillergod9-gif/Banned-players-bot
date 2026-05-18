import discord
from discord.ext import commands, tasks
from mcrcon import MCRcon
   import os
   from dotenv import load_file
   load_dotenv()

   TOKEN = os.getenv("DISCORD_TOKEN")
   RCON_PASSWORD = os.getenv("RCON_PASSWORD")
RCON_HOST = "Pro_Smp_00.aternos.me"  # Check your Aternos RCON port settings
RCON_PORT = 64826                      # Change t

# Global tracking variables
target_player = "PlayerName"
auto_unban_enabled = False

# Setup Bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

def send_rcon_command(command):
    """Helper function to execute commands on the Minecraft server."""
    try:
        with MCRcon(RCON_HOST, RCON_PASSWORD, port=RCON_PORT, timeout=5) as mcr:
            response = mcr.command(command)
            return response
    except Exception as e:
        return f"Error connecting to server RCON: {e}"

@bot.event
async def on_ready():
    print(f"Bot logged in as {bot.user.name}")
    auto_check_ban.start() # Start the loop when bot is ready

@bot.command(name="setplayer")
async def set_player(ctx, name: str):
    """Set the player username to monitor/unban."""
    global target_player
    target_player = name
    await ctx.send(f"🎯 Target player updated to: **{target_player}**")

@bot.command(name="autounban")
async def toggle_auto(ctx, status: str):
    """Turn auto-unban on or off (!autounban on / !autounban off)"""
    global auto_unban_enabled
    if status.lower() == "on":
        auto_unban_enabled = True
        await ctx.send("🔄 Auto-unban monitoring is now **ENABLED**.")
    else:
        auto_unban_enabled = False
        await ctx.send("🛑 Auto-unban monitoring is now **DISABLED**.")

@bot.command(name="unban")
async def force_unban(ctx):
    """Manually force an unban command through Discord."""
    await ctx.send(f"Sending manual unban for {target_player}...")
    reply = send_rcon_command(f"pardon {target_player}")
    await ctx.send(f"Server Response: `{reply}`")

# --- BACKGROUND AUTOMATION LOOP ---
@tasks.loop(seconds=30)  # Checks the ban list every 30 seconds
async def auto_check_ban():
    global auto_unban_enabled, target_player
    if not auto_unban_enabled or not target_player:
        return

    # Request the current banlist from the server
    raw_list = send_rcon_command("banlist players")
    
    # Check if the server response contains the target player's name
    if target_player.lower() in raw_list.lower():
        print(f"[Auto] Detectó que {target_player} está baneado. Desbaneando...")
        send_rcon_command(f"pardon {target_player}")

# Run the bot
bot.run(TOKEN)
the bot
bot.run(TOKEN)
