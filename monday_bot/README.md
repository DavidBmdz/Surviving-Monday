# Survive Monday: Discord + Email bots

One story (`story.py`), two ways to play. Edit `SCENES` in `story.py` to change the game.

## Discord bot
1. https://discord.com/developers/applications -> New Application -> Bot -> Reset Token (copy it).
2. OAuth2 -> URL Generator: scopes `bot` + `applications.commands` -> open the link to add the bot to your server.
3. Run:
   pip install -r requirements.txt
   export DISCORD_TOKEN=your_token   (Windows PowerShell: $env:DISCORD_TOKEN="your_token")
   python discord_bot.py
4. In Discord type /play

## Email bot
1. Create a NEW Gmail account just for the game. Turn on 2-step verification, then make an "App password".
2. Run:
   export GAME_EMAIL=yourgame@gmail.com
   export GAME_APP_PASSWORD=your_app_password
   python email_bot.py
3. Anyone emails that address, gets scene 1, and replies with 1 or 2 to continue.

## Keep it running for players
Bots only work while the script runs. Free hosting options: Hack Club Nest (nest.hackclub.com), Railway, or Fly.io.
Never commit your token or password to GitHub.
