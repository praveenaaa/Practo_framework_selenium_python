
import logging
import os

def get_logger():
    os.makedirs("reports/logs", exist_ok=True)
    logger = logging.getLogger("PractoLogger")
    logger.setLevel(logging.INFO)

    fh = logging.FileHandler("reports/logs/test.log")
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    fh.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(fh)

    return logger
