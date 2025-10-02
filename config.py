import os
import redis

class Config(object):
    # Bot Token from @BotFather
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
    
    # Telegram API credentials from https://my.telegram.org/apps
    APP_ID = int(os.environ.get("APP_ID", 12345))
    API_HASH = os.environ.get("API_HASH", "")
    
    # Mega.nz credentials (optional)
    MEGA_EMAIL = os.environ.get("MEGA_EMAIL", "")
    MEGA_PASSWORD = os.environ.get("MEGA_PASSWORD", "")
    
    # Bot username without '@'
    BOT_USERNAME = os.environ.get("BOT_USERNAME", "")
    
    # Owner ID
    OWNER_ID = int(os.environ.get("OWNER_ID", 0))
    
    # Redis Configuration (for Redis Cloud)
    REDIS_URL = os.environ.get("REDIS_URL", "")
    
    # Authorized users (can use multi-download)
    AUTH_USERS = set(int(x) for x in os.environ.get("AUTH_USERS", "").split()) if os.environ.get("AUTH_USERS") else set()
    
    # Download locations
    DOWNLOAD_LOCATION = "./DOWNLOADS"
    ADMIN_LOCATION = "./ADOWNLOADS" 
    CREDENTIALS_LOCATION = "./CREDENTIALS"
    THUMBNAIL_LOCATION = "./THUMBNAILS"
    
    # Redis connection helper
    def get_redis_connection(self):
        try:
            if self.REDIS_URL:
                return redis.from_url(self.REDIS_URL, decode_responses=True)
            return None
        except Exception as e:
            print(f"Redis connection error: {e}")
            return None

# Create config instance
Config = Config()