import discord
import random
from discord.ext import commands
from typing import Optional

class JoinLogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.welcome_messages = [
            "Yahoo! {user} just jumped into the server like Mario into a painting! 🎮",
            "Mama mia! Look who just warped in - it's {user}! 🌟",
            "Here we gooooo! {user} just collected enough stars to join our server! ⭐",
            "It's-a me, {user}! *jumps out of warp pipe* 🟢",
            "A new player has entered the game! Welcome {user}! 🍄",
            "Power Star acquired! {user} has joined the party! ✨",
            "Wahoo! {user} just did a triple jump into our server! 🦘",
            "{user} just found the secret warp zone to our server! 🎯",
            "Level up! {user} has discovered our awesome server! 🆙",
            "1-UP! {user} has joined the server! 🟢"
        ]
        # Hardcoded channel ID for join logs
        self.log_channel_id: int = 1388783713290293301

    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Send a welcome message when a new member joins"""
        if not self.log_channel_id:
            return

        channel = self.bot.get_channel(self.log_channel_id)
        if not channel:
            return

        welcome_message = random.choice(self.welcome_messages)
        formatted_message = welcome_message.format(user=member.mention)

        embed = discord.Embed(
            title="New Member!",
            description=formatted_message,
            color=discord.Color.green()
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
        embed.add_field(name="Account Created", value=member.created_at.strftime("%Y-%m-%d %H:%M:%S UTC"))
        embed.set_footer(text=f"Member #{len(member.guild.members)}")

        await channel.send(embed=embed)

def setup(bot):
    bot.add_cog(JoinLogs(bot))
