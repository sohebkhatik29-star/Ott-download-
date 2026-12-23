from pyrogram import Client, filters
from pyrogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from services.tmdb import search_multi, get_details, format_caption


@Client.on_message(filters.command(["movie", "search", "info"]) & filters.private)
async def movie_search(client: Client, message: Message):
    query = message.text.split(maxsplit=1)
    if len(query) < 2 or not query[1].strip():
        await message.reply_text("Usage: <code>/movie pushpa 2</code>")
        return

    q = query[1].strip()
    status = await message.reply_text(f"🔍 Searching: <b>{q}</b> ...")

    try:
        results = await search_multi(q, limit=8)
    except Exception as e:
        await status.edit_text(f"❌ Search failed: <code>{e}</code>")
        return

    if not results:
        await status.edit_text(f"Kuch nahi mila: <b>{q}</b>\nSpelling check karke try karo.")
        return

    buttons = []
    for r in results:
        label = r["title"]
        if r.get("year"):
            label += f" ({r['year']})"
        kind = "🎬" if r["media_type"] == "movie" else "📺"
        buttons.append(
            [
                InlineKeyboardButton(
                    f"{kind} {label}"[:60],
                    callback_data=f"det:{r['media_type']}:{r['id']}",
                )
            ]
        )
    buttons.append([InlineKeyboardButton("❌ Cancel", callback_data="det:cancel")])

    await status.edit_text(
        f"Results for <b>{q}</b> — select one:",
        reply_markup=InlineKeyboardMarkup(buttons),
    )


@Client.on_callback_query(filters.regex(r"^det:"))
async def details_callback(client: Client, query: CallbackQuery):
    parts = query.data.split(":")
    if len(parts) == 2 and parts[1] == "cancel":
        await query.message.edit_text("Cancelled.")
        await query.answer()
        return

    if len(parts) != 3:
        await query.answer("Invalid", show_alert=True)
        return

    _, media_type, tid = parts
    await query.answer("Loading...")

    try:
        details = await get_details(media_type, int(tid))
    except Exception as e:
        await query.message.edit_text(f"❌ Failed: <code>{e}</code>")
        return

    caption = format_caption(details)
    buttons = []
    if details.get("trailer_url"):
        buttons.append(
            [InlineKeyboardButton("🎬 Watch Trailer", url=details["trailer_url"])]
        )

    markup = InlineKeyboardMarkup(buttons) if buttons else None

    if details.get("poster"):
        try:
            await query.message.delete()
            await client.send_photo(
                chat_id=query.message.chat.id,
                photo=details["poster"],
                caption=caption[:1024],
                reply_markup=markup,
            )
            return
        except Exception:
            pass

    await query.message.edit_text(
        caption,
        reply_markup=markup,
        disable_web_page_preview=False,
    )
