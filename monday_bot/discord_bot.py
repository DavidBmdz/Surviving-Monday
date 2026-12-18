"""Discord version. Players type /play and click buttons.
Setup: pip install discord.py   |   set env var DISCORD_TOKEN   |   python discord_bot.py"""
import os
import discord
from discord import app_commands
from story import get_scene

COLORS = {"win": 0x06D6A0, "lose": 0xEF476F, None: 0xF9C74F}


def scene_embed(scene_id):
    s = get_scene(scene_id)
    return discord.Embed(title=f"{s['emoji']} {s['title']}", description=s["text"],
                         color=COLORS[s.get("kind")])


class SceneView(discord.ui.View):
    def __init__(self, scene_id, owner_id):
        super().__init__(timeout=600)
        self.owner_id = owner_id
        for label, target in get_scene(scene_id)["choices"]:
            btn = discord.ui.Button(label=label, style=discord.ButtonStyle.primary)
            btn.callback = self.make_callback(target)
            self.add_item(btn)

    def make_callback(self, target):
        async def callback(interaction: discord.Interaction):
            if interaction.user.id != self.owner_id:
                await interaction.response.send_message("This is not your game! Type /play to start yours.", ephemeral=True)
                return
            await interaction.response.edit_message(embed=scene_embed(target), view=SceneView(target, self.owner_id))
        return callback


class Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


bot = Bot()


@bot.tree.command(name="play", description="Start Survive Monday")
async def play(interaction: discord.Interaction):
    await interaction.response.send_message(embed=scene_embed("start"),
                                            view=SceneView("start", interaction.user.id))


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


bot.run(os.environ["DISCORD_TOKEN"])
