import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os

FILENAME = "smart_notes.txt"

# Load notes from file
def load_notes():
    notes = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    notes.append(line.strip())
    return notes

# Save notes to file
def save_notes():
    with open(FILENAME, "w", encoding="utf-8") as file:
        for note in notes:
            file.write(note + "\n")

# Add note with timestamp
def add_note():
    note = entry.get()
    if note:
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M")
        full_note = f"[{time_now}] {note}"
        notes.append(full_note)
        listbox.insert(tk.END, full_note)
        entry.delete(0, tk.END)
        save_notes()
    else:
        messagebox.showwarning("Warning", "Please enter a note")

# Delete selected note
def delete_note():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        notes.pop(selected)
        save_notes()
    except:
        messagebox.showwarning("Warning", "Please select a note to delete")

# Search notes
def search_notes():
    keyword = search_entry.get().lower()
    listbox.delete(0, tk.END)
    for note in notes:
        if keyword in note.lower():
            listbox.insert(tk.END, note)

# Show all notes
def show_all():
    listbox.delete(0, tk.END)
    for note in notes:
        listbox.insert(tk.END, note)
    search_entry.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("📝 Smart Notes App")
root.geometry("500x600")
root.configure(bg="#f0f0f0")

notes = load_notes()

# Input frame
frame_input = tk.Frame(root, bg="#f0f0f0")
frame_input.pack(pady=10)

tk.Label(frame_input, text="New Note:", bg="#f0f0f0", font=("Arial", 10)).pack(side=tk.LEFT)
entry = tk.Entry(frame_input, width=40, font=("Arial", 10))
entry.pack(side=tk.LEFT, padx=5)
btn_add = tk.Button(frame_input, text="➕ Add", command=add_note, bg="#4CAF50", fg="white")
btn_add.pack(side=tk.LEFT)

# Search frame
frame_search = tk.Frame(root, bg="#f0f0f0")
frame_search.pack(pady=5)

tk.Label(frame_search, text="Search:", bg="#f0f0f0", font=("Arial", 10)).pack(side=tk.LEFT)
search_entry = tk.Entry(frame_search, width=30, font=("Arial", 10))
search_entry.pack(side=tk.LEFT, padx=5)
btn_search = tk.Button(frame_search, text="🔍 Search", command=search_notes, bg="#2196F3", fg="white")
btn_search.pack(side=tk.LEFT)
btn_show_all = tk.Button(frame_search, text="📋 Show All", command=show_all, bg="#FF9800", fg="white")
btn_show_all.pack(side=tk.LEFT, padx=5)

# Delete button
btn_delete = tk.Button(root, text="❌ Delete Selected", command=delete_note, bg="#f44336", fg="white", width=20)
btn_delete.pack(pady=5)

# Listbox to display notes
listbox = tk.Listbox(root, width=70, height=20, font=("Arial", 10))
listbox.pack(pady=10, padx=10)

# Load notes into listbox
show_all()

root.mainloop()
```
