import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# -------------------------------
# File Category Extensions
# -------------------------------
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".py", ".c", ".cpp", ".java", ".html", ".css", ".js"]
}

# -------------------------------
# Organize Files Function
# -------------------------------
def organize_files(folder_path):
    if not os.path.exists(folder_path):
        messagebox.showerror("Error", "Folder path does not exist.")
        return

    files = os.listdir(folder_path)
    moved_count = 0

    for file in files:
        source = os.path.join(folder_path, file)

        # Skip folders
        if os.path.isdir(source):
            continue

        filename, extension = os.path.splitext(file)
        extension = extension.lower()

        folder_name = "Others"

        # Detect category
        for category, extensions in FILE_TYPES.items():
            if extension in extensions:
                folder_name = category
                break

        destination_folder = os.path.join(folder_path, folder_name)
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, file)

        try:
            shutil.move(source, destination)
            moved_count += 1
        except Exception as e:
            print(f"Error moving {file}: {e}")

    messagebox.showinfo("Success", f"{moved_count} files organized successfully!")

# -------------------------------
# Browse Folder
# -------------------------------
def browse_folder():
    path = filedialog.askdirectory()
    folder_entry.delete(0, tk.END)
    folder_entry.insert(0, path)

# -------------------------------
# Start Organizing
# -------------------------------
def start_organizing():
    folder_path = folder_entry.get().strip()

    if folder_path == "":
        messagebox.showwarning("Warning", "Please select a folder first.")
        return

    organize_files(folder_path)

# -------------------------------
# GUI Window
# -------------------------------
root = tk.Tk()
root.title("File Organizer Automation")
root.geometry("500x300")
root.configure(bg="#1e3a8a")

# Title
title_label = tk.Label(
    root,
    text="FILE ORGANIZER AUTOMATION",
    font=("Arial", 16, "bold"),
    bg="#1e3a8a",
    fg="white"
)
title_label.pack(pady=20)

# Label
path_label = tk.Label(
    root,
    text="Select Folder:",
    font=("Arial", 12),
    bg="#1e3a8a",
    fg="white"
)
path_label.pack()

# Entry Box
folder_entry = tk.Entry(root, width=45, font=("Arial", 11))
folder_entry.pack(pady=10)

# Browse Button
browse_btn = tk.Button(
    root,
    text="Browse",
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    command=browse_folder
)
browse_btn.pack(pady=5)

# Organize Button
organize_btn = tk.Button(
    root,
    text="Organize Files",
    font=("Arial", 12, "bold"),
    bg="#16a34a",
    fg="white",
    command=start_organizing
)
organize_btn.pack(pady=20)

# Footer
footer = tk.Label(
    root,
    text="Mini Project by Aden Chris Biju",
    font=("Arial", 10),
    bg="#1e3a8a",
    fg="white"
)
footer.pack(side="bottom", pady=10)

# Run Application
root.mainloop()