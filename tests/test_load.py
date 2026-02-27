from pathlib import Path
import sys

# Ensure src is importable
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from termcrm.data import load_crm_data

if __name__ == "__main__":
    data = load_crm_data()
    print(f"Loaded {len(data)} client(s) from crm.json")
