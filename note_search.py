from utils import get_all_note_files

def search_notes():
    """Prompts the user for a keyword and searches all notes for matches."""
    keyword = input("Enter keyword to search: ").lower()
    matching_found = False

    for filepath in get_all_note_files():
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                if keyword in line.lower():
                    print(f"Found in {filepath.name} -> \"{line.strip()}\"")
                    matching_found = True
    
    if not matching_found:
        print("No matching notes found.")
