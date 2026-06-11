from loguru import logger
import os

os.makedirs("data/logs", exist_ok=True)

logger.add(
    "data/logs/app.log",
    rotation="10 MB",
    retention="10 days",
    level="INFO"
)