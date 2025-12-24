import sys
from pathlib import Path

from src.api.app import app

project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))


def main():
    # trunk-ignore(bandit/B104)
    app.run(host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
