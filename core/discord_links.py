"""Resolve message permalinks using the current Discord channel, never public HTML."""

import re
from urllib.parse import urlsplit

from .fetch import Page, ReadError, checked_url


def message_target(url):
    parts = urlsplit(url)
    if parts.hostname not in (
        "discord.com",
        "www.discord.com",
        "canary.discord.com",
        "ptb.discord.com",
        "discordapp.com",
        "www.discordapp.com",
    ):
        return None
    match = re.fullmatch(r"/channels/(\d+|@me)/(\d+)/(\d+)/?", parts.path)
    return match.groups() if match else None


async def read_message(url, event):
    guild_id, channel_id, message_id = message_target(url)
    raw = getattr(getattr(event, "message_obj", None), "raw_message", None)
    channel = getattr(raw, "channel", None)
    guild = getattr(raw, "guild", None)
    # Bot visibility alone must not leak another channel into this conversation.
    if (
        str(getattr(channel, "id", "")) != channel_id
        or str(getattr(guild, "id", "")) != guild_id
    ):
        raise ReadError("僅可在原 Discord 頻道／討論串讀取該訊息連結；不讀取跨頻道內容")
    try:
        message = await channel.fetch_message(int(message_id))
    except Exception:
        raise ReadError(
            "無法取得 Discord 訊息；可能已刪除或缺少檢視頻道／讀取訊息歷史權限"
        ) from None
    if str(message.id) != message_id:
        raise ReadError("Discord 回傳的訊息 ID 不符合指定連結")
    page = Page(
        url,
        title="Discord 指定訊息",
        author=str(message.author),
        text=message.content or "",
    )
    for attachment in message.attachments:
        kind = attachment.content_type or ""
        if kind.startswith("image/"):
            page.images.append(checked_url(attachment.url))
        elif kind.startswith("video/"):
            page.has_video = True
    if not page.images:
        page.notes.append(
            "指定訊息沒有圖片附件；未使用網站預覽圖或其他訊息的圖片替代。"
        )
    return page
