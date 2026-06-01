import logging
import os

os.makedirs("logs", exist_ok=True)

def setup_logger():
    logging.basicConfig(
        filename="logs/trading.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )