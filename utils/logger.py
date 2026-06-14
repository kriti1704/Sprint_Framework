"""Logger utility used by tests to write framework-level logs."""

import logging
import os

class Logger:
    """Provides a centralized logger instance for test execution."""

    @staticmethod
    def get_logger(name=None):
        """Return a logger instance, creating the logs directory if needed."""

        os.makedirs("logs", exist_ok=True)
        logger = logging.getLogger(name or "automation")
        logger.setLevel(logging.INFO)
        logger.propagate = False

        if not logger.handlers:

            file_handler = logging.FileHandler(
                "logs/framework.log"
            )

            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )

            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

        return logger