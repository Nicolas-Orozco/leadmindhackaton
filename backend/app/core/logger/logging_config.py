from loguru import logger
from pathlib import Path
import sys

from app.core.pydantic_settings import settings

LOG_DIR = Path(settings.LOG_DIR)
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

def configure_logger() -> None:
    logger.remove()

    logger.add(
        sys.stdout,
        colorize=True,
        level="INFO",
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
               "<level>{level: <8}</level> | "
               "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
               "<level>{message}</level>",
    )

    logger.add(
        LOG_FILE,
        rotation="1 day",
        retention="7 days",       
        compression="zip",         
        level="DEBUG",      
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
        enqueue=True,   
        backtrace=False,
        diagnose=False
    )

    logger.info("✅ Loguru configurado correctamente.")

__all__ = ["logger", "configure_logger"]