import tkinter as tk
from tkinter import scrolledtext

class DevAICustomTerminal(tk.Frame):
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        self.text_area = scrolledtext.ScrolledText(
            self, bg="#1E1E1E", fg="#D4D4D4", insertbackground="white",
            font=("Courier", 11), wrap=tk.WORD, state=tk.DISABLED
        )
        self.text_area.grid(row=0, column=0, sticky="nsew")
        self.text_area.tag_config("INFO", fg="#569CD6")
        self.text_area.tag_config("SUCCESS", fg="#4EC9B0")
        self.text_area.tag_config("WARNING", fg="#CE9178")
        self.text_area.tag_config("ERROR", fg="#F44747")

    def log(self, message: str, tag: str = "INFO"):
        self.text_area.configure(state=tk.NORMAL)
        self.text_area.insert(tk.END, f"[{tag}] {message}\n", tag)
        self.text_area.see(tk.END)
        self.text_area.configure(state=tk.DISABLED)
        self.update_idletasks()
        
    def clear(self):
        self.text_area.configure(state=tk.NORMAL)
        self.text_area.delete("1.0", tk.END)
        self.text_area.configure(state=tk.DISABLED)
