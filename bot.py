import os
import discord

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("BOT_TOKEN bulunamadı!")

CHANNEL_ID = 1504912542965698580

class MyBot(discord.Client):
    async def on_ready(self):
        print(f"Bot aktif: {self.user}")
        channel = await self.fetch_channel(CHANNEL_ID)
        if not self.voice_clients:
            await channel.connect(self_deaf=True)
        print("Ses kanalına bağlandı!")

intents = discord.Intents.default()
bot = MyBot(intents=intents)
bot.run(TOKEN)
