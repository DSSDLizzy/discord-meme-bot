"""Discord bot: typing  pls meme  in a channel posts a random SFW meme from Reddit."""

import os
import random
import time
from collections import deque
from pathlib import Path

import aiohttp
import discord

TRIGGER = "pls meme"
SUBREDDITS = ["memes", "wholesomememes", "dankmemes", "ProgrammerHumor"]
BATCH = 50                     # memes fetched per subreddit
POOL_TTL_SECONDS = 15 * 60     # refresh the meme pool every 15 minutes
RECENT_LIMIT = 150             # do not repeat the last N memes
API = "https://meme-api.com/gimme/{sub}/{count}"
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp")


def load_token() -> str:
    """Read DISCORD_TOKEN from the environment or from a .env file next to this script."""
    token = os.environ.get("DISCORD_TOKEN")
    env_file = Path(__file__).with_name(".env")
    if not token and env_file.exists():
        for line in env_file.read_text(encoding="utf-8-sig").splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "DISCORD_TOKEN":
                token = value.strip().strip('"').strip("'")
    if not token or token == "tutaj_wklej_token_bota":
        raise SystemExit("Brak tokenu. Wpisz token bota do pliku .env (patrz INSTRUKCJA.md).")
    return token


def is_safe(meme: dict) -> bool:
    """Keep only SFW, non-spoiler image/GIF posts."""
    return (
        meme.get("nsfw") is False
        and meme.get("spoiler") is False
        and str(meme.get("url", "")).lower().endswith(IMAGE_EXT)
    )


class MemeSource:
    def __init__(self) -> None:
        self.pool: list[dict] = []
        self.fetched_at = 0.0
        self.recent: deque[str] = deque(maxlen=RECENT_LIMIT)

    async def refresh(self) -> None:
        pool: dict[str, dict] = {}
        timeout = aiohttp.ClientTimeout(total=20)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            for sub in SUBREDDITS:
                try:
                    async with session.get(API.format(sub=sub, count=BATCH)) as r:
                        if r.status != 200:
                            print(f"{sub}: HTTP {r.status}")
                            continue
                        data = await r.json(content_type=None)
                    for m in data.get("memes", []):
                        if is_safe(m):
                            pool[m["postLink"]] = m
                except (aiohttp.ClientError, TimeoutError, ValueError) as e:
                    print(f"{sub}: {e!r}")
        if pool:
            self.pool = list(pool.values())
            self.fetched_at = time.time()
            print(f"Pobrano {len(self.pool)} memów.")

    async def random_meme(self) -> dict | None:
        if not self.pool or time.time() - self.fetched_at > POOL_TTL_SECONDS:
            await self.refresh()
        fresh = [m for m in self.pool if m["postLink"] not in self.recent] or self.pool
        if not fresh:
            return None
        meme = random.choice(fresh)
        self.recent.append(meme["postLink"])
        return meme


intents = discord.Intents.default()
intents.message_content = True  # needed to read the text  pls meme
client = discord.Client(intents=intents)
memes = MemeSource()


@client.event
async def on_ready() -> None:
    await client.change_presence(activity=discord.Game(name=TRIGGER))
    print(f"Bot działa jako {client.user}. Napisz na kanale: {TRIGGER}")
    perms = discord.Permissions(view_channel=True, send_messages=True,
                                embed_links=True, read_message_history=True)
    invite = discord.utils.oauth_url(client.user.id, permissions=perms, scopes=("bot",))
    if client.guilds:
        print("Serwery, na których jest bot: " + ", ".join(g.name for g in client.guilds))
    else:
        print("UWAGA: bota nie ma na żadnym serwerze. Otwórz ten link i dodaj go:")
    print(f"Link do dodania bota: {invite}")


@client.event
async def on_message(message: discord.Message) -> None:
    if message.author.bot or message.content.strip().lower() != TRIGGER:
        return
    async with message.channel.typing():
        meme = await memes.random_meme()
    if meme is None:
        await message.channel.send("Nie udało się pobrać mema. Spróbuj za chwilę.")
        return
    embed = discord.Embed(title=meme["title"][:256], url=meme["postLink"], color=0xFF4500)
    embed.set_image(url=meme["url"])
    embed.set_footer(text=f"r/{meme['subreddit']} · 👍 {meme.get('ups', 0)}")
    await message.channel.send(embed=embed)


if __name__ == "__main__":
    client.run(load_token())
