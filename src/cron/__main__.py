import sys
from pathlib import Path

from src.cron.worker import logger, scheduler

ROOT = Path(sys.path[0]).resolve()
sys.path.insert(0, str(ROOT))


def main():
    logger.info("Starting cron worker")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Cron worker shutting down")


if __name__ == "__main__":
    main()
