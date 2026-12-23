from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton


@Client.on_message(filters.command("start") & filters.private)
async def start_cmd(client: Client, message: Message):
    text = (
        "🎬 <b>OTT Info Bot</b>\n\n"
        "Sirf <b>title</b>, <b>story</b> aur <b>official trailer</b>.\n"
        "Full movie download nahi hota.\n\n"
        "<b>Commands:</b>\n"
        "/movie &lt;name&gt; — search movie / show\n"
        "/help — help\n\n"
        "Example:\n"
        "<code>/movie pushpa 2</code>"
    )
    await message.reply_text(text, disable_web_page_preview=True)


@Client.on_message(filters.command("help") & filters.private)
async def help_cmd(client: Client, message: Message):
    await message.reply_text(
        "🔍 <b>Kaise use karein</b>\n\n"
        "1. <code>/movie movie name</code> likho\n"
        "2. List se sahi title choose karo\n"
        "3. Bot dega: title, year, rating, genres, story, official trailer link\n\n"
        "Example: <code>/movie jaat 2025</code>"
    )
