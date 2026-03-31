# bot_format

Минимальный Telegram-бот на aiogram 3.x.

Что делает:
- принимает текст сообщения или caption;
- возвращает безопасную версию этого текста для MarkdownV2;
- возвращает безопасную версию этого текста для HTML.

## Запуск

1. Создай виртуальное окружение:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Установи зависимости:

```bash
pip install -r requirements.txt
```

3. Создай `.env` на основе `.env.example` и вставь токен бота.

4. Запусти:

```bash
python bot.py
```