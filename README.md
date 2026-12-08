# Discord Meme Bot

A simple Discord bot: type **pls meme** in a text channel and it posts a random SFW meme from
Reddit (r/memes, r/wholesomememes, r/dankmemes, r/ProgrammerHumor) via
[meme-api.com](https://meme-api.com).

## Quick start

1. Create a bot at https://discord.com/developers/applications, enable
   **MESSAGE CONTENT INTENT** and copy its token.
2. Copy `.env.example` to `.env` and put your token there.
3. Invite the bot with the `bot` scope and the permissions View Channels, Send Messages,
   Embed Links, Read Message History.
4. Run:
   ```
   pip install -r requirements.txt
   python bot.py
   ```
   On Windows you can just double-click `start.bat`.

Step-by-step guide in Polish: [INSTRUKCJA.md](INSTRUKCJA.md).
Running 24/7 on a Linux server (systemd), in Polish: [HOSTING.md](HOSTING.md).

Memes are filtered by Reddit's NSFW/spoiler flags; that depends on Reddit tagging, so it is not
a perfect filter.

## License

MIT – see [LICENSE](LICENSE).
