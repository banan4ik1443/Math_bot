"""
Telegram-бот для математического теста (Mini App).

Что делает:
- /start — присылает кнопку, которая открывает тест прямо внутри Telegram
- ставит постоянную кнопку рядом со скрепкой в чате, тоже открывающую тест

Перед запуском:
1. Создай бота через @BotFather в Telegram, получи токен
2. Размести math-quest.html на каком-нибудь HTTPS-хостинге
   (например GitHub Pages или Netlify — см. инструкцию в чате)
3. Впиши токен и ссылку ниже (или передай через переменные окружения)
"""

import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, MenuButtonWebApp
from telegram.ext import Application, CommandHandler, ContextTypes

# === НАСТРОЙКИ ===========================================================
BOT_TOKEN = os.environ.get("BOT_TOKEN", "ВСТАВЬ_СЮДА_ТОКЕН_ОТ_BOTFATHER")
WEBAPP_URL = os.environ.get("WEBAPP_URL", "https://ВСТАВЬ_СЮДА_ССЫЛКУ_НА_СВОЙ_HTTPS_САЙТ")
# ==========================================================================


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("📐 Открыть тест", web_app=WebAppInfo(url=WEBAPP_URL))]]
    await update.message.reply_text(
        "Привет! Это тест по математике: степени, корни и показательные функции.\n\n"
        "Нажми на кнопку ниже, чтобы начать 👇",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def setup_menu_button(app: Application):
    # постоянная кнопка рядом со скрепкой в чате (необязательно, но удобно)
    await app.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="Тест", web_app=WebAppInfo(url=WEBAPP_URL))
    )


def main():
    if "ВСТАВЬ_СЮДА" in BOT_TOKEN or "ВСТАВЬ_СЮДА" in WEBAPP_URL:
        raise SystemExit(
            "Сначала впиши BOT_TOKEN и WEBAPP_URL в начале файла "
            "(или задай их через переменные окружения)."
        )

    app = Application.builder().token(BOT_TOKEN).post_init(setup_menu_button).build()
    app.add_handler(CommandHandler("start", start))

    print("Бот запущен. Останови через Ctrl+C.")
    app.run_polling()


if __name__ == "__main__":
    main()
