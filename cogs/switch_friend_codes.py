import discord
from discord.ext import commands
import json
import os
import re
from datetime import datetime

# File to store friend code data
FRIEND_CODES_FILE = 'friend_codes.json'

# Load or initialize friend code data
if os.path.exists(FRIEND_CODES_FILE):
    with open(FRIEND_CODES_FILE, 'r') as f:
        friend_codes = json.load(f)
else:
    friend_codes = {}

def save_friend_codes():
    """Save friend codes to JSON file"""
    with open(FRIEND_CODES_FILE, 'w') as f:
        json.dump(friend_codes, f, indent=4)

def validate_friend_code(code: str) -> bool:
    """Validate Nintendo Switch friend code format (SW-XXXX-XXXX-XXXX)"""
    # Remove any spaces and hyphens
    code = code.replace(" ", "").replace("-", "")
    # Check if it's exactly 12 digits
    if not re.match(r"^[0-9]{12}$", code):
        return False
    return True

def format_friend_code(code: str) -> str:
    """Format friend code to SW-XXXX-XXXX-XXXX format"""
    # Remove any spaces and hyphens
    code = code.replace(" ", "").replace("-", "")
    # Format as SW-XXXX-XXXX-XXXX
    return f"SW-{code[:4]}-{code[4:8]}-{code[8:]}"

class SwitchFriendCodes(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.slash_command(name="setfc", description="Set your Nintendo Switch friend code")
    async def set_friend_code(self, ctx, friend_code: str):
        """Set your Nintendo Switch friend code"""
        # Remove "SW-" prefix if present
        friend_code = friend_code.upper().replace("SW-", "")
        
        if not validate_friend_code(friend_code):
            await ctx.respond("Invalid friend code format! Please use the format: XXXX-XXXX-XXXX or SW-XXXX-XXXX-XXXX")
            return

        formatted_code = format_friend_code(friend_code)
        user_id = str(ctx.author.id)
        friend_codes[user_id] = {
            "friend_code": formatted_code,
            "last_updated": datetime.now().isoformat()
        }
        save_friend_codes()

        embed = discord.Embed(
            title="Friend Code Set!",
            description=f"Your Nintendo Switch friend code has been set to: `{formatted_code}`",
            color=discord.Color.green()
        )
        embed.set_thumbnail(url="https://assets.nintendo.com/image/upload/f_auto/q_auto/dpr_2.0/c_scale,w_300/ncom/en_US/switch/site-design-update/hardware/switch/nintendo-switch-oled-model-white-set/gallery/image01")
        await ctx.respond(embed=embed)

    @commands.slash_command(name="fc", description="Get your or someone else's Nintendo Switch friend code")
    async def get_friend_code(self, ctx, user: discord.Member = None):
        """Get your or someone else's Nintendo Switch friend code"""
        target_user = user if user else ctx.author
        user_id = str(target_user.id)

        if user_id not in friend_codes:
            if user:
                await ctx.respond(f"{target_user.display_name} hasn't set their friend code yet!")
            else:
                await ctx.respond("You haven't set your friend code yet! Use `/setfc` to set it.")
            return

        friend_data = friend_codes[user_id]
        embed = discord.Embed(
            title=f"{target_user.display_name}'s Friend Code",
            description=f"`{friend_data['friend_code']}`",
            color=discord.Color.blue()
        )
        embed.set_thumbnail(url=target_user.avatar.url if target_user.avatar else target_user.default_avatar.url)
        await ctx.respond(embed=embed)

async def setup(bot):
    await bot.add_cog(SwitchFriendCodes(bot))
