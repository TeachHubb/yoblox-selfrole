import os

import discord
from dotenv import load_dotenv
from discord.ext import commands
from discord.ui import View, Button

# ==========================================================
# LOAD ENVIRONMENT
# ==========================================================

load_dotenv()

TOKEN = os.getenv("TOKEN")

if not TOKEN:
    raise ValueError(
        "TOKEN tidak ditemukan!\n"
        "Pastikan file .env berada pada folder yang sama dengan bot.py"
    )

# ==========================================================
# YOBLOX CONFIG
# ==========================================================

BOT_NAME = "YOBLOX"

BOT_PREFIX = "!"

EMBED_COLOR = discord.Color.blurple()

EMBED_FOOTER = "YOBLOX • Community"

# ==========================================================
# CHANNEL CONFIG
# ==========================================================

# Channel tempat panel Self Role dikirim
SELF_ROLE_CHANNEL = 1470498490818756877

# ==========================================================
# ROLE CONFIG
# ==========================================================

# Ganti dengan ID Role Citizen
CITIZEN_ROLE = 1438554888845000784

# ==========================================================
# GIF BANNER
# ==========================================================

GIF_URL = (
    "https://cdn.discordapp.com/attachments/1470498490818756877/1490736800090689687/standard_2.gif?ex=6a4dc595&is=6a4c7415&hm=8640860778d9a819e9e7908acbb88db0250227196fc1d482f6294dda0f3bd89c&"
)

# ==========================================================
# BOT INTENTS
# ==========================================================

intents = discord.Intents.default()

intents.guilds = True
intents.members = True
intents.message_content = True
intents.presences = True

# ==========================================================
# CREATE BOT
# ==========================================================

bot = commands.Bot(
    command_prefix=BOT_PREFIX,
    intents=intents,
    help_command=None
)

# ==========================================================
# CONSTANT
# ==========================================================

SUCCESS_COLOR = discord.Color.green()

ERROR_COLOR = discord.Color.red()

REMOVE_COLOR = discord.Color.orange()

BUTTON_LABEL = "Citizen"

BUTTON_EMOJI = "🔰"

BUTTON_STYLE = discord.ButtonStyle.success

BUTTON_CUSTOM_ID = "yoblox_citizen"

# ==========================================================
# EMBED DESCRIPTION
# ==========================================================

SELFROLE_DESCRIPTION = (
    "## 📌 INFORMATION\n\n"

    "👋 Selamat datang di **YOBLOX Community!**\n"

    "🔰 Ambil role **Citizen** untuk mendapatkan akses penuh ke seluruh server.\n"

    "🌐 Jelajahi berbagai channel, ikuti event komunitas, dan temui member baru.\n"

    "✨ Kami senang kamu menjadi bagian dari **YOBLOX**.\n\n"

    "━━━━━━━━━━━━━━━━━━━━━━\n\n"

    "## 🔰 CITIZEN ROLE\n\n"

    "Tekan tombol **Citizen** di bawah untuk mendapatkan "
    "atau menghapus role kapan saja."
)
# ==========================================================
# CITIZEN ROLE VIEW
# ==========================================================

class CitizenRoleView(View):

    def __init__(self):
        super().__init__(timeout=None)

        citizen_button = Button(
            label=BUTTON_LABEL,
            emoji=BUTTON_EMOJI,
            style=BUTTON_STYLE,
            custom_id=BUTTON_CUSTOM_ID
        )

        citizen_button.callback = self.citizen_callback

        self.add_item(citizen_button)

    async def citizen_callback(
        self,
        interaction: discord.Interaction
    ):

        member = interaction.guild.get_member(
            interaction.user.id
        )

        role = interaction.guild.get_role(
            CITIZEN_ROLE
        )

        # ==========================================
        # VALIDATION
        # ==========================================

        if member is None:

            return await interaction.response.send_message(
                "❌ Member tidak ditemukan.",
                ephemeral=True
            )

        if role is None:

            return await interaction.response.send_message(
                "❌ Role Citizen tidak ditemukan.",
                ephemeral=True
            )

        me = interaction.guild.me

        if role >= me.top_role:

            return await interaction.response.send_message(
                (
                    "❌ Role Citizen berada di atas role bot.\n\n"
                    "Pindahkan role bot ke atas Role Citizen."
                ),
                ephemeral=True
            )

        # ==========================================
        # REMOVE ROLE
        # ==========================================

        if role in member.roles:

            try:

                await member.remove_roles(
                    role,
                    reason="YOBLOX Self Role"
                )

                embed = discord.Embed(
                    title="🔰 Citizen Role",
                    description=(
                        f"Role {role.mention} berhasil dihapus.\n\n"
                        "Kamu dapat mengambil role kembali kapan saja."
                    ),
                    color=REMOVE_COLOR
                )

                embed.set_footer(
                    text=EMBED_FOOTER
                )

                return await interaction.response.send_message(
                    embed=embed,
                    ephemeral=True
                )

            except discord.Forbidden:

                return await interaction.response.send_message(
                    (
                        "❌ Bot tidak memiliki izin "
                        "**Manage Roles**."
                    ),
                    ephemeral=True
                )

        # ==========================================
        # ADD ROLE
        # ==========================================

        try:

            await member.add_roles(
                role,
                reason="YOBLOX Self Role"
            )

            embed = discord.Embed(
                title="🎉 Selamat Datang!",
                description=(
                    f"Role {role.mention} berhasil ditambahkan.\n\n"
                    "Selamat datang di **YOBLOX Community!**\n\n"
                    "Semoga betah dan selamat menikmati komunitas kami. 🚀"
                ),
                color=SUCCESS_COLOR
            )

            if interaction.guild.icon:

                embed.set_thumbnail(
                    url=interaction.guild.icon.url
                )

            embed.set_footer(
                text=EMBED_FOOTER
            )

            await interaction.response.send_message(
                embed=embed,
                ephemeral=True
            )

        except discord.Forbidden:

            await interaction.response.send_message(
                (
                    "❌ Bot tidak memiliki permission "
                    "**Manage Roles**."
                ),
                ephemeral=True
            )

        except Exception as e:

            await interaction.response.send_message(
                f"❌ Terjadi kesalahan.\n```{e}```",
                ephemeral=True
            )
# ==========================================================
# BOT READY
# ==========================================================

@bot.event
async def on_ready():

    # Persistent Button
    bot.add_view(CitizenRoleView())

    print("=" * 60)
    print("✅ BOT BERHASIL ONLINE")
    print("=" * 60)
    print(f"🤖 Bot Name : {bot.user}")
    print(f"🆔 Bot ID   : {bot.user.id}")
    print(f"📚 Guild    : {len(bot.guilds)}")
    print("=" * 60)

    activity = discord.Activity(
        type=discord.ActivityType.watching,
        name="YOBLOX Community 🔰"
    )

    await bot.change_presence(
        status=discord.Status.online,
        activity=activity
    )

    print("✅ Persistent Button Loaded")
    print("✅ Status Updated")
    print("🚀 YOBLOX Ready!")
# ==========================================================
# COMMAND : PING
# ==========================================================

@bot.command(
    name="ping",
    help="Melihat latency bot."
)
async def ping(ctx):

    latency = round(bot.latency * 1000)

    embed = discord.Embed(
        title="🏓 Pong!",
        description=(
            f"**Latency:** `{latency} ms`\n\n"
            "Bot berjalan dengan normal."
        ),
        color=EMBED_COLOR
    )

    embed.set_footer(
        text=EMBED_FOOTER
    )

    await ctx.send(embed=embed)


# ==========================================================
# COMMAND : SELF ROLE PANEL
# ==========================================================

@bot.command(
    name="selfrole",
    help="Mengirim panel Self Role."
)
@commands.has_permissions(administrator=True)
async def selfrole(ctx):

    channel = bot.get_channel(SELF_ROLE_CHANNEL)

    if channel is None:

        return await ctx.send(
            "❌ Channel Self Role tidak ditemukan."
        )

    # Hapus command agar chat bersih
    try:
        await ctx.message.delete()
    except discord.Forbidden:
        pass

    embed = discord.Embed(
        title="🎭 YOBLOX",
        description=SELFROLE_DESCRIPTION,
        color=EMBED_COLOR
    )

    # GIF Banner
    if GIF_URL:
        embed.set_image(url=GIF_URL)

    # Logo Server
    if ctx.guild.icon:
        embed.set_thumbnail(
            url=ctx.guild.icon.url
        )

    embed.set_footer(
        text=EMBED_FOOTER
    )

    await channel.send(
        embed=embed,
        view=CitizenRoleView()
    )

    success = discord.Embed(
        description="✅ Panel Self Role berhasil dikirim.",
        color=SUCCESS_COLOR
    )

    await ctx.send(
        embed=success,
        delete_after=5
    )


# ==========================================================
# COMMAND ERROR
# ==========================================================

@selfrole.error
async def selfrole_error(ctx, error):

    if isinstance(error, commands.MissingPermissions):

        embed = discord.Embed(
            title="❌ Permission Ditolak",
            description=(
                "Kamu harus memiliki permission "
                "**Administrator** untuk menggunakan command ini."
            ),
            color=ERROR_COLOR
        )

        return await ctx.send(
            embed=embed,
            delete_after=5
        )

    raise error

# ==========================================================
# RUN BOT
# ==========================================================

if __name__ == "__main__":

    try:

        print("=" * 60)
        print(f"🚀 Menjalankan {BOT_NAME}")
        print("=" * 60)

        bot.run(TOKEN)

    except discord.LoginFailure:

        print("\n❌ TOKEN BOT INVALID")
        print("Silakan periksa kembali TOKEN pada file .env")

    except KeyboardInterrupt:

        print("\n🛑 Bot dihentikan oleh pengguna.")

    except Exception as e:

        print(f"\n❌ Terjadi kesalahan saat menjalankan bot:")
        print(e)
