import logging
import os
import sys

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import config
try:
    from config import Config
except Exception as e:
    logger.error(f"Config import error: {e}")
    sys.exit(1)

from pyrogram import Client, idle

# Create bot class
class MegaDownloaderBot:
    def __init__(self):
        self.app = None
        
    def create_directories(self):
        """Create essential directories"""
        directories = [
            Config.DOWNLOAD_LOCATION,
            Config.THUMBNAIL_LOCATION,
            Config.CREDENTIALS_LOCATION
        ]
        
        for directory in directories:
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
                logger.info(f"Created directory: {directory}")
    
    async def start_bot(self):
        """Start the bot"""
        try:
            # Create directories
            self.create_directories()
            
            # Bot client setup
            self.app = Client(
                "MegaDownloaderBot",
                api_id=Config.APP_ID,
                api_hash=Config.API_HASH,
                bot_token=Config.BOT_TOKEN,
                plugins={"root": "plugins"}
            )
            
            # Start the bot
            await self.app.start()
            logger.info("🤖 Mega Downloader Bot Started Successfully!")
            logger.info(f"👤 Bot Info: {await self.app.get_me()}")
            
            # Keep running
            await idle()
            
        except Exception as e:
            logger.error(f"Bot startup error: {e}")
        finally:
            if self.app:
                await self.app.stop()
                logger.info("Bot stopped")

if __name__ == "__main__":
    bot = MegaDownloaderBot()
    
    # Import asyncio for async execution
    import asyncio
    asyncio.run(bot.start_bot())