# Математический тест — Telegram Mini App

## Шаг 1. Размести сайт (math-quest.html)
Любой HTTPS-хостинг подходит — Telegram требует именно HTTPS.
- GitHub Pages или Netlify — см. инструкцию в чате выше (бесплатно, пару минут)
- Получишь ссылку вида `https://твой-сайт.netlify.app/math-quest.html`

## Шаг 2. Создай бота
1. Открой в Telegram @BotFather
2. Команда `/newbot`, придумай имя и юзернейм
3. Получишь токен вида `123456789:AAExxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` — сохрани его

## Шаг 3. Настрой и запусти бота
```bash
pip install -r requirements.txt

# впиши свои значения:
export BOT_TOKEN="токен_от_botfather"
export WEBAPP_URL="https://твой-сайт.netlify.app/math-quest.html"

python bot.py
```
Либо просто открой `bot.py` и впиши токен и ссылку прямо в начало файла вместо переменных окружения.

## Шаг 4. Проверь
Напиши своему боту `/start` в Telegram — появится кнопка «📐 Открыть тест»,
которая открывает тест прямо внутри приложения, на весь экран.

## Чтобы бот работал постоянно на сервере
Простой и надёжный способ — `systemd`:
```bash
sudo nano /etc/systemd/system/mathquest-bot.service
```
```ini
[Unit]
Description=Math Quest Telegram Bot
After=network.target

[Service]
WorkingDirectory=/путь/до/папки/с/bot.py
Environment="BOT_TOKEN=токен_от_botfather"
Environment="WEBAPP_URL=https://твой-сайт.netlify.app/math-quest.html"
ExecStart=/usr/bin/python3 bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl enable --now mathquest-bot
```
Так бот будет сам перезапускаться при сбоях и после перезагрузки сервера.

Альтернатива без своего сервера — бесплатный воркер на Railway.app или Render.com:
просто заливаешь эти 3 файла в репозиторий на GitHub и подключаешь его там.
