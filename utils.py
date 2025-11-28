from pathlib import Path
from datetime import datetime

def get_today_filename():
    """Generates a date-based filename for notes."""
    today = datetime.now().strftime("%Y-%m-%d")
    return Path(f"notes/{today}_notes.txt")

def ensure_notes_folder_exists():
    """Ensures the 'notes' folder exists."""
    notes_folder = Path("notes")
    notes_folder.mkdir(exist_ok=True)

def get_all_note_files():
    """Returns a list of all note files in the 'notes' folder."""
    ensure_notes_folder_exists()
    return list(Path("notes").glob("*.txt"))
