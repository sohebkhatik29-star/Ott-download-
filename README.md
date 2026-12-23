# OTT Info Bot (Telegram)

Telegram bot that returns **only**:
- Movie / show **title**
- **Story** (synopsis)
- **Official trailer** (YouTube via TMDB)

**Does not download full movies or OTT streams.**

## Setup

1. Clone repo and install:
```bash
pip install -r requirements.txt
```

2. Copy env:
```bash
cp .env.example .env
```

3. Fill `.env`:
- `BOT_TOKEN` — from [@BotFather](https://t.me/BotFather)
- `TMDB_API_KEY` — from [TMDB API](https://www.themoviedb.org/settings/api)
- `API_ID` / `API_HASH` — from [my.telegram.org](https://my.telegram.org) (recommended)

4. Run:
```bash
python bot.py
```

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome |
| `/help` | Help |
| `/movie <name>` | Search movie or TV show |

Example: `/movie pushpa 2`

## Deploy (Render / VPS)

- Start command: `python bot.py`
- Set the same env vars in the host dashboard.
