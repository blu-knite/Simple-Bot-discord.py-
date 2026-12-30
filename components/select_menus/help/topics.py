"""Help topic select menu handler."""
import discord


custom_id = "help_topic"


HELP_TOPICS = {
    "general": {
        "title": "📋 General Commands",
        "content": "**Prefix Commands:**\n`!ping` - Check latency\n`!say <message>` - Bot repeats message\n`!roll [sides]` - Roll a dice\n`!coinflip` - Flip a coin\n`!choose <opt1> | <opt2>` - Choose between options\n\n**Slash Commands:**\n`/ping` - Check latency\n`/serverinfo` - Server info\n`/userinfo [member]` - User info\n`/botinfo` - Bot info"
    },
    "moderation": {
        "title": "🛡️ Moderation Commands",
        "content": "**Slash Commands:**\n`/kick <member> [reason]` - Kick a member\n`/ban <member> [reason] [delete_days]` - Ban a member\n`/clear <amount>` - Clear messages\n\n**Prefix Commands:**\n`!purge <amount>` - Delete messages"
    },
    "economy": {
        "title": "💰 Economy Commands",
        "content": "**Slash Commands:**\n`/balance [member]` - Check balance\n`/daily` - Claim daily reward\n`/pay <member> <amount>` - Pay someone\n`/leaderboard` - Top balances"
    },
    "admin": {
        "title": "⚙️ Admin Commands",
        "content": "**Prefix Commands (Admin only):**\n`!reload <type> <category> <name>` - Reload a component\n`!components` - List loaded components"
    }
}


async def execute(interaction: discord.Interaction, values: list):
    topic = values[0]
    data = HELP_TOPICS.get(topic, {"title": "Unknown", "content": "Topic not found."})

    embed = discord.Embed(title=data["title"], description=data["content"], color=0x5865F2)
    await interaction.response.send_message(embed=embed, ephemeral=True)
