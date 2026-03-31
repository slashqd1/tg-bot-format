import asyncio
import html
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv


def escape_markdown_v2(text: str) -> str:
    special_chars = r"_[]()~`>#+-=|{}.!*"
    return "".join(f"\\{char}" if char in special_chars else char for char in text)


def build_formats(text: str) -> tuple[str, str]:
    markdown_text = escape_markdown_v2(text)
    html_text = html.escape(text)
    return markdown_text, html_text


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Create a .env file based on .env.example")


dp = Dispatcher()


@dp.message(CommandStart())
async def handle_start(message: Message) -> None:
    await message.answer(
        "Пришли мне текст или подпись к медиа, а я верну две версии: MarkdownV2 и HTML."
    )


@dp.message(F.text | F.caption)
async def handle_message(message: Message) -> None:
    source_text = message.text or message.caption

    if not source_text:
        await message.answer("Не удалось получить текст из сообщения.")
        return

    markdown_text, html_text = build_formats(source_text)

    response = (
        "<b>MarkdownV2</b>\n"
        f"<pre><code>{html.escape(markdown_text)}</code></pre>\n\n"
        "<b>HTML</b>\n"
        f"<pre><code>{html.escape(html_text)}</code></pre>"
    )

    await message.answer(response, parse_mode=ParseMode.HTML)


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
