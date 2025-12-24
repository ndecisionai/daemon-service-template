import sys
from pathlib import Path

from src.api.app import app

ROOT = Path(sys.path[0]).resolve()
sys.path.insert(0, str(ROOT))


def main():
    # trunk-ignore(bandit/B104)
    app.run(host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
