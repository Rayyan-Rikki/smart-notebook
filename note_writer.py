from utils import get_today_filename, ensure_notes_folder_exists

def add_note():
    """Prompts the user for a note and saves it to a date-based file."""
    note = input("Enter your note: ")
    ensure_notes_folder_exists()
    filename = get_today_filename()
    
    with open(filename, "a", encoding="utf-8") as f:
        f.write(note + "\n")
    print(f"Note saved to {filename.name}")
