from app.core.logger.repo import LoggerRepository
from app.core.logger.logging_config import logger

class LoguruLogger(LoggerRepository):
    def __init__(
            self,
            logger
            ):
        self.logger = logger

    def info(self, message: str) -> None:
        self.logger.info(message)

    def error(self, message: str) -> None:
        self.logger.error(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def debug(self, message: str) -> None:
        self.logger.debug(message)

def get_logger() -> LoggerRepository:
    return LoguruLogger(logger=logger)