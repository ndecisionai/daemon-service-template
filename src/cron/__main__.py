import sys
from pathlib import Path

from src.cron.worker import logger, scheduler

project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


def main():
    logger.info("Starting cron worker")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Cron worker shutting down")


if __name__ == "__main__":
    main()
