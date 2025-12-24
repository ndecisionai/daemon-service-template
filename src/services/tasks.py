import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(sys.path[0]).resolve()
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
LAST_RUN_FILE = DATA_DIR / "last_run.txt"


def run_job():
    ts = datetime.now(timezone.utc).isoformat() + "Z"
    LAST_RUN_FILE.write_text(ts)
    print(f"Job ran at {ts}")
    return ts


def get_last_run():
    if LAST_RUN_FILE.exists():
        return LAST_RUN_FILE.read_text()
    return None
