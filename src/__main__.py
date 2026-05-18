import sys
from pathlib import Path

print(Path(sys.path[0]).parent.resolve())
