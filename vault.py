import json
import os
from datetime import datetime
from pathlib import Path

class KnowledgeVault:
    def __init__(self, data_file="vault_data.json"):
        self.data_file = data_file
        self.notes = self.load_notes()
    
    def load_notes(self):
        """Load notes from JSON file or create empty vault"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_notes(self):
        """Save notes to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.notes, f, indent=2)
    
    def create_note(self, title, content, tags=None):
        """Create a new note with title, content, and optional tags"""
        if title in self.notes:
            print(f"❌ Note '{title}' already exists!")
            return False
        
        self.notes[title] = {
            "content": content,
            "created": datetime.now().isoformat(),
            "modified": datetime.now().isoformat(),
            "tags": tags if tags else []
        }
        self.save_notes()
        print(f"✅ Note '{title}' created successfully!")
        return True
    
    def view_note(self, title):
        """View a specific note"""
        if title not in self.notes:
            print(f"❌ Note '{title}' not found!")
            return False
        
        note = self.notes[title]
        print(f"\n{'='*50}")
        print(f"📝 {title}")
        print(f"{'='*50}")
        print(f"Content:\n{note['content']}")
        if note.get('tags'):
            print(f"\nTags: {', '.join(note['tags'])}")
        print(f"Created: {note['created']}")
        print(f"Modified: {note['modified']}")
        print(f"{'='*50}\n")
        return True
    
    def list_all_notes(self):
        """List all notes with brief info"""
        if not self.notes:
            print("📭 No notes in vault!")
            return
        
        print(f"\n{'='*50}")
        print("📚 All Notes")
        print(f"{'='*50}")
        for i, (title, note) in enumerate(self.notes.items(), 1):
            preview = note['content'][:50] + "..." if len(note['content']) > 50 else note['content']
            tags_str = f" | Tags: {', '.join(note['tags'])}" if note.get('tags') else ""
            print(f"{i}. {title}")
            print(f"   Preview: {preview}{tags_str}\n")
        print(f"{'='*50}\n")
    
    def search_notes(self, query):
        """Search notes by title or content"""
        query_lower = query.lower()
        results = {}
        
        for title, note in self.notes.items():
            if query_lower in title.lower() or query_lower in note['content'].lower():
                results[title] = note
        
        if not results:
            print(f"❌ No notes found matching '{query}'")
            return
        
        print(f"\n{'='*50}")
        print(f"🔍 Search Results for '{query}' ({len(results)} found)")
        print(f"{'='*50}")
        for title, note in results.items():
            preview = note['content'][:40] + "..." if len(note['content']) > 40 else note['content']
            print(f"📌 {title}: {preview}\n")
        print(f"{'='*50}\n")
    
    def edit_note(self, title, new_content):
        """Edit an existing note"""
        if title not in self.notes:
            print(f"❌ Note '{title}' not found!")
            return False
        
        self.notes[title]['content'] = new_content
        self.notes[title]['modified'] = datetime.now().isoformat()
        self.save_notes()
        print(f"✅ Note '{title}' updated successfully!")
        return True
    
    def delete_note(self, title):
        """Delete a note"""
        if title not in self.notes:
            print(f"❌ Note '{title}' not found!")
            return False
        
        confirm = input(f"⚠️  Are you sure you want to delete '{title}'? (yes/no): ")
        if confirm.lower() == 'yes':
            del self.notes[title]
            self.save_notes()
            print(f"✅ Note '{title}' deleted!")
            return True
        else:
            print("❌ Deletion cancelled.")
            return False
    
    def add_tag(self, title, tags):
        """Add tags to an existing note"""
        if title not in self.notes:
            print(f"❌ Note '{title}' not found!")
            return False
        
        tag_list = [t.strip() for t in tags.split(',')]
        self.notes[title]['tags'].extend(tag_list)
        self.notes[title]['tags'] = list(set(self.notes[title]['tags']))  # Remove duplicates
        self.save_notes()
        print(f"✅ Tags added to '{title}'!")
        return True
    
    def search_by_tag(self, tag):
        """Search notes by tag"""
        results = {title: note for title, note in self.notes.items() if tag in note.get('tags', [])}
        
        if not results:
            print(f"❌ No notes found with tag '{tag}'")
            return
        
        print(f"\n{'='*50}")
        print(f"🏷️  Notes with tag '{tag}' ({len(results)} found)")
        print(f"{'='*50}")
        for title in results:
            print(f"📌 {title}\n")
        print(f"{'='*50}\n")
    
    def export_notes(self, format_type="txt"):
        """Export all notes to file"""
        export_dir = "exported_notes"
        if not os.path.exists(export_dir):
            os.makedirs(export_dir)
        
        if format_type == "txt":
            filename = f"{export_dir}/vault_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                for title, note in self.notes.items():
                    f.write(f"{'='*50}\n{title}\n{'='*50}\n")
                    f.write(f"{note['content']}\n\n")
            print(f"✅ Notes exported to {filename}")
        elif format_type == "json":
            filename = f"{export_dir}/vault_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w') as f:
                json.dump(self.notes, f, indent=2)
            print(f"✅ Notes exported to {filename}")

def display_menu():
    """Display main menu"""
    print(f"\n{'='*50}")
    print("📚 Personal Knowledge Vault")
    print(f"{'='*50}")
    print("1. Create Note")
    print("2. View Note")
    print("3. List All Notes")
    print("4. Search Notes")
    print("5. Edit Note")
    print("6. Delete Note")
    print("7. Add Tags")
    print("8. Search by Tag")
    print("9. Export Notes")
    print("0. Exit")
    print(f"{'='*50}\n")

def main():
    vault = KnowledgeVault()
    
    while True:
        display_menu()
        choice = input("Enter your choice (0-9): ").strip()
        
        if choice == '1':
            title = input("Note title: ").strip()
            content = input("Note content: ").strip()
            tags_input = input("Tags (comma-separated, optional): ").strip()
            tags = [t.strip() for t in tags_input.split(',')] if tags_input else []
            vault.create_note(title, content, tags)
        
        elif choice == '2':
            title = input("Enter note title to view: ").strip()
            vault.view_note(title)
        
        elif choice == '3':
            vault.list_all_notes()
        
        elif choice == '4':
            query = input("Search query: ").strip()
            vault.search_notes(query)
        
        elif choice == '5':
            title = input("Enter note title to edit: ").strip()
            new_content = input("New content: ").strip()
            vault.edit_note(title, new_content)
        
        elif choice == '6':
            title = input("Enter note title to delete: ").strip()
            vault.delete_note(title)
        
        elif choice == '7':
            title = input("Enter note title: ").strip()
            tags = input("Tags to add (comma-separated): ").strip()
            vault.add_tag(title, tags)
        
        elif choice == '8':
            tag = input("Enter tag to search: ").strip()
            vault.search_by_tag(tag)
        
        elif choice == '9':
            format_choice = input("Export format (txt/json): ").strip().lower()
            if format_choice in ['txt', 'json']:
                vault.export_notes(format_choice)
            else:
                print("❌ Invalid format!")
        
        elif choice == '0':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    main()