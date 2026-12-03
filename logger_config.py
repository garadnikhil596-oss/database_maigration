
import logging
import os

# Create logs folder
os.makedirs("logs", exist_ok=True)

# Create logger
logger = logging.getLogger("MigrationLogger")

logger.setLevel(logging.INFO)

# Avoid duplicate handlers
if not logger.handlers:

    # File Handler
    file_handler = logging.FileHandler(
        "logs/migration.log",
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)

    # Formatter
    formatter = logging.Formatter(
        "%(asctime)s | %(name)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
