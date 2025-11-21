import discord
import aiohttp
import os
import logging
from discord import Intents

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('jerry_bot')

class JerryBot(discord.Client):
    def __init__(self, n8n_webhook_url: str):
        intents = Intents.all()
        super().__init__(intents=intents)
        self.n8n_webhook_url = n8n_webhook_url
        self.session = None

    async def setup_hook(self):
        self.session = aiohttp.ClientSession()

    async def close(self):
        if self.session:
            await self.session.close()
        await super().close()

    async def on_ready(self):
        logger.info(f'✅ Jerry Bot is online! Logged in as {self.user}')

    async def on_message(self, message):
        # Ignore messages from bots
        if message.author.bot:
            return

        # Check if bot is mentioned or message starts with !jerry
        bot_mentioned = self.user in message.mentions
        is_jerry_command = message.content.lower().startswith('!jerry')
        
        if not (bot_mentioned or is_jerry_command):
            return

        logger.info(f'📨 Message from {message.author}: {message.content}')

        try:
            # Prepare payload for n8n
            payload = {
                'content': message.content,
                'channel_id': str(message.channel.id),
                'user_id': str(message.author.id),
                'username': message.author.display_name,
                'clean_content': await self.clean_message_content(message),
                'attachments': [
                    {
                        'url': attachment.url,
                        'filename': attachment.filename,
                        'content_type': attachment.content_type
                    }
                    for attachment in message.attachments
                ]
            }

            # Send to n8n
            async with self.session.post(self.n8n_webhook_url, json=payload) as response:
                if response.status == 200:
                    logger.info('✅ Message sent to n8n successfully')
                else:
                    logger.error(f'❌ Failed to send to n8n: {response.status}')

        except Exception as e:
            logger.error(f'💥 Error processing message: {e}')

    async def clean_message_content(self, message):
        """Remove bot mentions from message content"""
        content = message.content
        # Remove bot mention
        if self.user in message.mentions:
            content = content.replace(f'<@{self.user.id}>', '').replace(f'<@!{self.user.id}>', '')
        # Remove !jerry command
        if content.lower().startswith('!jerry'):
            content = content[6:].strip()
        return content.strip()

# Run the bot
if __name__ == '__main__':
    n8n_webhook = os.getenv('N8N_WEBHOOK_URL', 'https://n8n.tartanpd.org/webhook/jerry-bot')
    bot_token = os.getenv('DISCORD_BOT_TOKEN')
    
    if not bot_token:
        logger.error('❌ DISCORD_BOT_TOKEN environment variable is required')
        exit(1)
    
    bot = JerryBot(n8n_webhook)
    bot.run(bot_token)