from pyrogram import filters
from pyrogram.types import Message

from AnkitMusic import app
from AnkitMusic.core.call import autoplay_chats
from AnkitMusic.utils.decorators import AdminRightsCheck
from config import BANNED_USERS


@app.on_message(filters.command(["autoplay"]) & filters.group & ~BANNED_USERS)
@AdminRightsCheck
async def autoplay_toggle(cli, message: Message, _, chat_id):
    usage = (
        "<b>Example :</b>\n\n"
        "/autoplay <code>on</code> - keep playing similar songs\n"
        "/autoplay <code>off</code> - stop autoplay"
    )
    if len(message.command) != 2:
        state = "ON" if chat_id in autoplay_chats else "OFF"
        return await message.reply_text(f"Autoplay is <b>{state}</b>.\n\n{usage}")
    option = message.command[1].lower()
    if option in ("on", "enable"):
        autoplay_chats.add(chat_id)
        return await message.reply_text(
            f"Autoplay <b>ON</b> by {message.from_user.mention}.\n"
            "When the queue ends, a new song will play automatically."
        )
    if option in ("off", "disable"):
        autoplay_chats.discard(chat_id)
        return await message.reply_text(
            f"Autoplay <b>OFF</b> by {message.from_user.mention}."
        )
    return await message.reply_text(usage)
