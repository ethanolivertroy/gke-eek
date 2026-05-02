import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
APP_SRC = ROOT / "app" / "src"

if str(APP_SRC) not in sys.path:
    sys.path.insert(0, str(APP_SRC))
