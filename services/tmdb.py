"""TMDB metadata + official trailer only (no full movie download)."""
from __future__ import annotations

import httpx
from config import TMDB_API_KEY, TMDB_BASE, TMDB_IMG

TIMEOUT = 20.0


async def _get(path: str, params: dict | None = None) -> dict:
    if not TMDB_API_KEY:
        raise RuntimeError("TMDB_API_KEY missing in .env")
    q = {"api_key": TMDB_API_KEY}
    if params:
        q.update(params)
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        r = await client.get(f"{TMDB_BASE}{path}", params=q)
        r.raise_for_status()
        return r.json()


async def search_multi(query: str, limit: int = 8) -> list[dict]:
    """Search movies + TV. Returns compact list for buttons."""
    data = await _get("/search/multi", {"query": query, "include_adult": "false", "language": "en-US"})
    results = []
    for item in data.get("results", []):
        media = item.get("media_type")
        if media not in ("movie", "tv"):
            continue
        title = item.get("title") or item.get("name") or "Unknown"
        year = (item.get("release_date") or item.get("first_air_date") or "")[:4]
        results.append(
            {
                "id": item["id"],
                "media_type": media,
                "title": title,
                "year": year,
                "poster": f"{TMDB_IMG}{item['poster_path']}" if item.get("poster_path") else None,
                "overview": (item.get("overview") or "").strip(),
            }
        )
        if len(results) >= limit:
            break
    return results


async def get_details(media_type: str, tmdb_id: int) -> dict:
    """Full title, story, genres, rating + best official trailer YouTube key."""
    path = f"/{media_type}/{tmdb_id}"
    data = await _get(path, {"language": "en-US", "append_to_response": "videos"})

    title = data.get("title") or data.get("name") or "Unknown"
    year = (data.get("release_date") or data.get("first_air_date") or "")[:4]
    overview = (data.get("overview") or "").strip() or "Story not available."
    genres = ", ".join(g["name"] for g in data.get("genres", [])[:5]) or "N/A"
    rating = data.get("vote_average")
    rating_s = f"{rating:.1f}/10" if isinstance(rating, (int, float)) and rating else "N/A"
    poster = f"{TMDB_IMG}{data['poster_path']}" if data.get("poster_path") else None
    runtime = data.get("runtime") or (
        (data.get("episode_run_time") or [None])[0] if media_type == "tv" else None
    )

    trailer_key = _pick_trailer(data.get("videos", {}).get("results", []))
    trailer_url = f"https://www.youtube.com/watch?v={trailer_key}" if trailer_key else None

    return {
        "id": tmdb_id,
        "media_type": media_type,
        "title": title,
        "year": year,
        "overview": overview,
        "genres": genres,
        "rating": rating_s,
        "runtime": runtime,
        "poster": poster,
        "trailer_key": trailer_key,
        "trailer_url": trailer_url,
    }


def _pick_trailer(videos: list) -> str | None:
    """Prefer official YouTube Trailer, then Teaser."""
    yt = [v for v in videos if v.get("site") == "YouTube" and v.get("key")]
    for kind in ("Trailer", "Teaser", "Clip"):
        for v in yt:
            if v.get("type") == kind and v.get("official", True):
                return v["key"]
        for v in yt:
            if v.get("type") == kind:
                return v["key"]
    return yt[0]["key"] if yt else None


def format_caption(d: dict) -> str:
    lines = [
        f"<b>{d['title']}</b>" + (f" ({d['year']})" if d.get("year") else ""),
        f"⭐ <b>Rating:</b> {d.get('rating', 'N/A')}",
        f"🎭 <b>Genres:</b> {d.get('genres', 'N/A')}",
    ]
    if d.get("runtime"):
        lines.append(f"⏱ <b>Runtime:</b> {d['runtime']} min")
    lines.append("")
    lines.append(f"<b>Story:</b>\n{d.get('overview', 'N/A')}")
    if d.get("trailer_url"):
        lines.append("")
        lines.append(f"🎬 <b>Trailer:</b> <a href=\"{d['trailer_url']}\">Watch on YouTube</a>")
    else:
        lines.append("")
        lines.append("🎬 <b>Trailer:</b> Not found on TMDB")
    return "\n".join(lines)
