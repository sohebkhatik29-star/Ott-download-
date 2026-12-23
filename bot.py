"""
OTT Info Bot — title, story (synopsis), official trailer only.
No full movie / stream download.
"""
import logging
import sys

from pyrogram import Client

from config import API_ID, API_HASH, BOT_TOKEN, TMDB_API_KEY

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
log = logging.getLogger("OttInfoBot")


def main():
    if not BOT_TOKEN:
        log.error("BOT_TOKEN missing — set in .env")
        sys.exit(1)
    if not TMDB_API_KEY:
        log.error("TMDB_API_KEY missing — set in .env")
        sys.exit(1)

    # API_ID/HASH optional for bot-only; pyrogram still expects them
    api_id = API_ID or 6
    api_hash = API_HASH or "eb06d4abfb49dc3eeb1aeb98ae0f581e"

    app = Client(
        "ott_info_bot",
        api_id=api_id,
        api_hash=api_hash,
        bot_token=BOT_TOKEN,
        plugins={"root": "handlers"},
    )

    log.info("Starting OTT Info Bot (metadata + trailer only)...")
    app.run()


if __name__ == "__main__":
    main()
