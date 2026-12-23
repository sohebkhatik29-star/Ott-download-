"""Async wrapper around yt-dlp CLI for official trailers."""
from __future__ import annotations

import asyncio
import glob
import os
from pathlib import Path


async def run_ytdlp(url: str, outtmpl: str, fmt: str) -> tuple[bool, str | None]:
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--no-warnings",
        "--quiet",
        "--merge-output-format",
        "mp4",
        "-f",
        fmt,
        "-o",
        outtmpl,
        url,
    ]
    try:
        proc = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        _, err = await asyncio.wait_for(proc.communicate(), timeout=180)
        if proc.returncode != 0:
            return False, None

        # Resolve actual file from template
        pattern = outtmpl.replace("%(ext)s", "*")
        matches = sorted(glob.glob(pattern), key=os.path.getmtime, reverse=True)
        if matches:
            return True, matches[0]

        # fallback: any file in dir
        parent = Path(outtmpl).parent
        files = [str(p) for p in parent.iterdir() if p.is_file()]
        if files:
            return True, files[0]
        return False, None
    except Exception:
        return False, None
