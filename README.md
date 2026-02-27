# TermCRM (Minimal)

A minimalist Terminal CRM (TermCRM) built with Python and Textual. This first iteration provides a split-screen UI: a DataTable of clients on the left and a static Detail Panel on the right. It includes a small data generator that creates `data/crm.json` with 5 mock clients if it doesn't exist.

Quick start

1. Create and activate a virtual environment (Python 3.9+).

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
python run.py
```

Notes

- This iteration focuses on the UI layout and safe data loading only. No CRUD or interactive modals yet.
- The data file is created at `data/crm.json` next to the project root.
