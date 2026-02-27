from pathlib import Path
import json
from typing import List, Dict

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
CRM_PATH = DATA_DIR / "crm.json"


def ensure_crm_json() -> Path:
    """Ensure a crm.json exists at DATA_DIR/crm.json. If missing, create one with 5 mock clients.

    Returns the Path to the crm.json file.
    """
    if not DATA_DIR.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not CRM_PATH.exists():
        mock_clients: List[Dict] = [
            {
                "company": "Alpine Consulting",
                "contact_person": "Sofia Meier",
                "status": "Lead",
                "deal_value": 12000,
                "notes": "Initial contact from conference."
            },
            {
                "company": "Bern Logistics",
                "contact_person": "Lukas Frei",
                "status": "Meeting Set",
                "deal_value": 25000,
                "notes": "Meeting scheduled to discuss integration."
            },
            {
                "company": "Canton Media",
                "contact_person": "Nina Hofstad",
                "status": "Lead",
                "deal_value": 5000,
                "notes": "Requested pricing."
            },
            {
                "company": "Davos Engineering",
                "contact_person": "Marco Steiner",
                "status": "Closed",
                "deal_value": 75000,
                "notes": "Signed contract Q4."
            },
            {
                "company": "Eiger Foods",
                "contact_person": "Clara Meili",
                "status": "Meeting Set",
                "deal_value": 18000,
                "notes": "Demo completed; awaiting feedback."
            }
        ]
        with CRM_PATH.open("w", encoding="utf-8") as f:
            json.dump(mock_clients, f, indent=2, ensure_ascii=False)
    return CRM_PATH


def load_crm_data() -> List[Dict]:
    """Load and return CRM data as a list of dicts. Ensures file exists first."""
    ensure_crm_json()
    try:
        with CRM_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            else:
                # fallback: wrap single dict into list
                return [data]
    except Exception:
        return []
