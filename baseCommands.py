import discord
from discord import app_commands
from discord.ext import commands
import checks
import datetime

class BaseCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command()
    async def extend(self, interaction: discord.Interaction):
        await interaction.response.send_message("Extension")

    @commands.command()
    async def test(self, ctx):
        await ctx.send("Test Recieved")

    @commands.hybrid_command()
    async def hybrid(self, ctx):
        await ctx.send("Hybrid")

    @app_commands.command(name="clear-dms")
    @checks.is_me()
    async def clearDMs(self, interaction: discord.Interaction, userid: str, time: str):
        user = await self.bot.fetch_user(int(userid))
        print(user.name)
        afterTime = datetime.datetime.fromtimestamp(int(time))
        await user.create_dm()
        async for message in user.dm_channel.history(after = afterTime):
            if message.author == self.bot.user:
                print(message.content)
                await message.delete()
        await interaction.response.send_message("messages cleared up to the timestamp", ephemeral=True)

    '''@commands.Cog.listener()
    async def on_message(self, message):
        print("Message Detected in Base Commands")'''

    @app_commands.command()
    @checks.is_me() #<< there's a real version of this, but keeping this for reference on making custom checks
    #@app_commands.checks.()
    async def reload(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True, thinking=True)
        await self.bot.reloadCogs(interaction)
        await interaction.followup.send(content = "success", ephemeral = True)

    @app_commands.command()
    @app_commands.checks.has_permissions(administrator=True)
    async def admin_only(self, interaction: discord.Interaction):
        await interaction.response.send_message(content= "hello admin!", ephemeral= True)

async def setup(bot):
    print("baseCommands loading")
    await bot.add_cog(BaseCommands(bot))