import sys
from pathlib import Path

# Ensure src is on sys.path so `import termcrm` works when running from project root
ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from termcrm.app import TermCRMApp

if __name__ == "__main__":
    TermCRMApp().run()
