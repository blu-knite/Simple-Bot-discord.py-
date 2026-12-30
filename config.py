"""Bot configuration - single server setup."""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Bot
    TOKEN = os.getenv("DISCORD_TOKEN")
    CLIENT_ID = int(os.getenv("DISCORD_CLIENT_ID", "0"))
    SERVER_ID = int(os.getenv("DISCORD_SERVER_ID", "0"))
    PREFIX = os.getenv("BOT_PREFIX", "!")

    # Dashboard
    DASHBOARD_HOST = os.getenv("DASHBOARD_HOST", "0.0.0.0")
    DASHBOARD_PORT = int(os.getenv("DASHBOARD_PORT", "8080"))
    DASHBOARD_SECRET = os.getenv("DASHBOARD_SECRET", "change-me-in-production")

    # Logging
    LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))

    # Database
    DB_PATH = os.path.join(os.path.dirname(__file__), "db", "bot.db")

    # Feature toggles
    AUTO_SYNC_SLASH = os.getenv("AUTO_SYNC_SLASH", "true").lower() == "true"

config = Config()
