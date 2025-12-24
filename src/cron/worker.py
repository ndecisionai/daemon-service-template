import logging
import os

from apscheduler.schedulers.blocking import BlockingScheduler

from src.services.tasks import run_job

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

scheduler = BlockingScheduler()
interval_seconds = int(os.environ.get("CRON_INTERVAL_SECONDS", "60"))


@scheduler.scheduled_job("interval", seconds=interval_seconds)
def scheduled_task():
    logger.info("Running scheduled job")
    run_job()
