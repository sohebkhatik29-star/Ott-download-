import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
API_ID = int(os.getenv("API_ID", "0") or 0)
API_HASH = os.getenv("API_HASH", "").strip()
TMDB_API_KEY = os.getenv("TMDB_API_KEY", "").strip()
ADMINS = [int(x) for x in os.getenv("ADMINS", "").split() if x.strip().isdigit()]

TMDB_BASE = "https://api.themoviedb.org/3"
TMDB_IMG = "https://image.tmdb.org/t/p/w500"
