# Smart Notebook

Smart Notebook is an offline digital notebook that allows users to add, save, and search notes.

## How to Run the Project

1. Ensure you have Python installed.
2. Navigate to the project directory in your terminal.
3. Run the `main.py` file:
   ```bash
   python main.py
   ```

## How Notes are Saved

Notes are saved automatically in the `notes/` folder. Each note is appended to a text file named according to the date in `YYYY-MM-DD_notes.txt` format.

## How Search Works

The search functionality allows you to search for keywords across all `.txt` files in the `notes/` directory. The search is case-insensitive, and it will display the filename and the matching line.

## Example Interaction

```
Welcome to Smart Notebook 🧠
1. Add Note
2. Search Notes
3. Exit
Choose: 1
Enter your note: Today I learned about AI tools like ChatGPT.
Note saved to 2025-10-29_notes.txt

Choose: 2
Enter keyword to search: AI
Found in 2025-10-29_notes.txt -> "Today I learned about AI tools like ChatGPT."
```
