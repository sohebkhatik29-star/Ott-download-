# OTT Info Bot (Telegram)

Returns **only**:
- Title, year, rating, genres
- Story (synopsis)
- **Official trailer** (downloads YouTube trailer via TMDB key and sends as video)

Does **not** download full movies or OTT streams.

## Requirements

- Python 3.10+
- `ffmpeg` in PATH (needed by yt-dlp to merge trailer audio/video)
- Env vars in `.env` (see `.env.example`)

```bash
pip install -r requirements.txt
cp .env.example .env
# fill BOT_TOKEN, TMDB_API_KEY, API_ID, API_HASH
python bot.py
```

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome |
| `/help` | Help |
| `/movie <name>` | Search → details + trailer file |

Telegram bot video limit ~50MB; trailers are fetched at ≤720p when possible.
