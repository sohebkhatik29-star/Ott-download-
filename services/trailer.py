"""Download official YouTube trailer only (short promo clips)."""
from __future__ import annotations

import asyncio
import os
import tempfile
from pathlib import Path

from utils_ytdlp import run_ytdlp


async def download_youtube_trailer(video_key: str, title: str = "trailer") -> str | None:
    """
    Download YouTube video by key to a temp .mp4 path.
    Returns file path or None on failure.
    Caps ~720p to stay under Telegram bot limits when possible.
    """
    if not video_key:
        return None

    url = f"https://www.youtube.com/watch?v={video_key}"
    safe = "".join(c if c.isalnum() or c in " _-" else "_" for c in (title or "trailer"))[:40].strip() or "trailer"
    tmpdir = tempfile.mkdtemp(prefix="ott_trailer_")
    outtmpl = str(Path(tmpdir) / f"{safe}.%(ext)s")

    # Prefer mp4 <=720p, fallback best under size-friendly formats
    fmt = (
        "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/"
        "best[height<=720][ext=mp4]/"
        "best[height<=720]/"
        "best"
    )

    ok, path = await run_ytdlp(url, outtmpl, fmt)
    if ok and path and os.path.isfile(path):
        # Telegram practical limit ~50MB for bots
        if os.path.getsize(path) > 49 * 1024 * 1024:
            try:
                os.remove(path)
            except OSError:
                pass
            return None
        return path
    return None


def cleanup_path(path: str | None) -> None:
    if not path:
        return
    try:
        p = Path(path)
        if p.is_file():
            p.unlink(missing_ok=True)
        parent = p.parent
        if parent.exists() and parent.name.startswith("ott_trailer_"):
            for child in parent.iterdir():
                child.unlink(missing_ok=True)
            parent.rmdir()
    except OSError:
        pass
