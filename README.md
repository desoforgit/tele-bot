# Telegram Bot (aiogram 3.22.0)

This repository contains a minimal Telegram bot built with [aiogram 3.22.0](https://docs.aiogram.dev). The bot implements a `/start` command that greets the user and demonstrates the recommended project structure for aiogram 3.x.

## Prerequisites

- Python 3.10 or newer
- A Telegram bot token (obtainable via [BotFather](https://t.me/BotFather))

## Setup

1. **Clone the repository** and move into the project directory.
2. **Create and activate a virtual environment** (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Export your bot token** (replace `YOUR_TOKEN` with the value provided by BotFather):

   ```bash
   export BOT_TOKEN="YOUR_TOKEN"
   ```

   On Windows PowerShell, use:

   ```powershell
   $Env:BOT_TOKEN = "YOUR_TOKEN"
   ```

## Running the bot

Run the bot with:

```bash
python -m bot.main
```

Once started, the bot will begin polling Telegram for updates. Open your bot in the Telegram app and send `/start` to receive a welcome message.

## Project structure

```
.
├── bot
│   ├── __init__.py
│   ├── config.py
│   ├── handlers
│   │   ├── __init__.py
│   │   └── start.py
│   └── main.py
├── requirements.txt
└── README.md
```

- `bot/config.py` loads runtime settings (such as the bot token) from environment variables.
- `bot/handlers/` contains message handlers. Currently only the `/start` handler is implemented.
- `bot/main.py` wires everything together and runs polling. Logging is configured here to aid in debugging.

## Logging and error handling

Basic logging is enabled with `INFO` level to provide insight into the bot's lifecycle. Unexpected exceptions during polling are logged before being re-raised to avoid silent failures.

## Environment variables

- `BOT_TOKEN` (**required**): the token obtained from BotFather. The application will exit with an error if this variable is not set when you run the bot.

## Next steps

You can extend the bot by adding additional routers and handlers inside the `bot/handlers` package. Remember to register new routers in `bot/handlers/__init__.py` so they are included when the bot starts.
