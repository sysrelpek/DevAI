import tkinter as tk
from tkinter import filedialog

class DevAIProjectSelector(tk.Frame):
    def __init__(self, parent, on_path_changed_callback=None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.on_path_changed = on_path_changed_callback
        
        self.grid_columnconfigure(1, weight=1)
        
        self.label = tk.Label(self, text="Target Path:", font=("Helvetica", 10, "bold"))
        self.label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        self.path_entry = tk.Entry(self, font=("Helvetica", 10), bg="#2D2D2D", fg="white", insertbackground="white")
        self.path_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        self.browse_btn = tk.Button(self, text="Browse Folder", command=self.browse_directory, bg="#3C3C3C", fg="white")
        self.browse_btn.grid(row=0, column=2, padx=5, pady=5, sticky="e")

    def browse_directory(self):
        selected_dir = filedialog.askdirectory(title="Select Target Engineering Project Workspace")
        if selected_dir:
            self.path_entry.delete(0, tk.END)
            self.path_entry.insert(0, selected_dir)
            if self.on_path_changed:
                self.on_path_changed(selected_dir)

    def get_selected_path(self) -> str:
        return self.path_entry.get().strip()
