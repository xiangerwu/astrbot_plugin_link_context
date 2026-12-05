import types
import unittest
from unittest.mock import AsyncMock

from tests.test_link_context import fetch, PACKAGE
import importlib

discord_links = importlib.import_module(PACKAGE + ".core.discord_links")


class DiscordLinksTests(unittest.IsolatedAsyncioTestCase):
    async def test_exact_attachment_no_public_preview_or_cross_channel(self):
        url = "https://discord.com/channels/11/22/33"
        attachment = types.SimpleNamespace(
            content_type="image/jpeg", url="https://cdn.discordapp.com/a.jpg?ex=123"
        )
        message = types.SimpleNamespace(
            id=33, author="Alice", content="這張", attachments=[attachment]
        )
        channel = types.SimpleNamespace(
            id=22, fetch_message=AsyncMock(return_value=message)
        )
        event = types.SimpleNamespace(
            message_obj=types.SimpleNamespace(
                raw_message=types.SimpleNamespace(
                    channel=channel, guild=types.SimpleNamespace(id=11)
                )
            )
        )
        page = await discord_links.read_message(url, event)
        self.assertEqual(page.images, [attachment.url])
        channel.fetch_message.assert_awaited_once_with(33)
        channel.fetch_message.reset_mock()
        with self.assertRaises(fetch.ReadError):
            await discord_links.read_message(
                "https://discord.com/channels/11/44/33", event
            )
        channel.fetch_message.assert_not_awaited()
        channel.fetch_message.side_effect = PermissionError()
        with self.assertRaises(fetch.ReadError):
            await discord_links.read_message(url, event)
        web = types.SimpleNamespace(read=AsyncMock())
        with self.assertRaises(fetch.ReadError):
            await fetch.Reader(web).read(url)
        web.read.assert_not_awaited()
