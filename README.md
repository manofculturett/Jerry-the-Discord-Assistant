Jerry the Discord Assistant
===========================

> A friendly Discord companion that keeps your server informed and engaged.

![Jerry the Discord Assistant logo](./assets/jerry.png)

The source artwork lives in `assets/jerry.png`, so feel free to reuse it for embeds, docs, or social previews.

## Overview

Jerry is a lightweight Discord bot built with Python that listens to custom webhooks and responds with curated updates, playful quips, or whatever workflows you wire up in `webhook/discord_bot.py`. The configuration lives in `jerry.json`, making it easy to tune Jerry’s personality without redeploying.

## Features

- Config-driven behavior via `jerry.json`
- Webhook listener for piping in external events
- Modular Python code in `webhook/` ready for additional commands
- Docker Compose setup for one-command local runs

## Getting Started

1. Copy `.env.example` (if available) to `.env` and fill in your Discord token plus any API keys Jerry needs.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Launch the bot locally:
   ```
   python webhook/discord_bot.py
   ```
   or use Docker:
   ```
   docker compose up --build
   ```

## Development Tips

- Update `jerry.json` to tweak responses or add new triggers.
- Extend `webhook/discord_bot.py` with new commands, embeds, or slash interactions.
- Run linting/tests before committing (add your preferred tools here).

## License

Choose a license (e.g., MIT) and document it here so contributors know how Jerry can be used.