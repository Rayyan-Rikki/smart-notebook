import sys
from io import StringIO
from note_writer import add_note
from note_search import search_notes

def display_menu():
    """Displays the main menu options."""
    print("\nWelcome to Smart Notebook 🧠")
    print("1. Add Note")
    print("2. Search Notes")
    print("3. Exit")

def main():
    """Main function to run the Smart Notebook application."""
    while True:
        display_menu()
        choice = input("Choose: ")

        if choice == '1':
            add_note()
        elif choice == '2':
            search_notes()
        elif choice == '3':
            print("Goodbye! Notes saved successfully.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
