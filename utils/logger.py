import logging
import os

from utils.logging_formatter import RequestFormatter

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

LOG_DIR = os.path.join(
    BASE_DIR,
    "logs"
)

os.makedirs(
    LOG_DIR,
    exist_ok=True
)

LOG_FILE = os.path.join(
    LOG_DIR,
    "ingestion.log"
)

logger = logging.getLogger("AI")

logger.setLevel(logging.INFO)

logger.handlers.clear()

file_handler = logging.FileHandler(LOG_FILE)

formatter = RequestFormatter(

    "%(asctime)s | %(request_id)s | %(username)s | %(levelname)s | %(message)s"

)

file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

logger.propagate = False