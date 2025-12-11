# 📚 Personal Knowledge Vault

A simple, clean terminal app for managing your notes in one place.

## What It Does

- **Create** notes with title, content, and tags
- **View** your notes anytime
- **Search** by keyword or tag
- **Edit** existing notes
- **Delete** notes you don't need
- **Export** all notes to a file
- **Saves automatically** to `vault_data.json`

## Setup & Run

### Requirements
- Python 3.7+
- That's it! (no external packages needed)

### How to Run

```bash
python vault.py
```

Then just follow the menu and pick what you want to do (1-9).

## How It Works

**Main Menu Options:**
1. Create a new note
2. View a specific note
3. See all your notes
4. Search notes by keyword
5. Search notes by tag
6. Edit a note
7. Delete a note
8. Add tags to existing notes
9. Search by specific tag
10. Export notes (txt/json)
0. Exit

## Example Usage

```
Choose an option: 1
Note title: Python Tips
Note content: Use list comprehensions for cleaner code
Tags (optional): python, programming
✅ Note 'Python Tips' created successfully!

Choose an option: 3
[Shows all your notes]

Choose an option: 4
Search query: python
🔍 Search Results for 'python':
📌 Python Tips: Use list comprehensions...
```

## Files & Data

**vault_data.json** - Your notes are stored here (auto-created)
```json
{
  "Note Title": {
    "content": "Your note text",
    "created": "2025-01-15T10:30:00.000000",
    "modified": "2025-01-15T10:30:00.000000",
    "tags": ["tag1", "tag2"]
  }
}
```

**exported_notes/** - Created when you export (contains backup files)

## Code Structure

The app uses a simple **KnowledgeVault class** that handles:
- Loading/saving notes from the JSON file
- Creating, viewing, editing, deleting notes
- Searching by keyword or tag
- Exporting to different formats

Each function does one thing well, making it easy to understand and modify.

## Why This Design?

- **JSON format** = Easy to read, debug, and extend
- **Class-based** = Organized and maintainable
- **Metadata tracking** = Timestamps help you track changes
- **Tags** = Powerful way to organize notes

## Ideas to Extend It

1. Add password protection for sensitive notes
2. Support markdown formatting
3. Organize notes into categories
4. Sort by date or tag
5. Add note ratings/priority
6. Cloud backup feature

## Testing It Out

- Create a note with special characters (should work fine)
- Add multiple tags and search by them
- Edit a note and check the modification time updated
- Export and check the file looks good
- Close and reopen - your notes are still there!

## Troubleshooting

**"Note not found"** - Check the exact title/ID
**"File error"** - Make sure vault_data.json is in the same folder
**Can't type in menu** - Just type your choice and press Enter

