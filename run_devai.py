import tkinter as tk
import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from ui.main_window import DevAIMainWindow

def launch_devai_application():
    print("🐝 Launching DevAI Workspace Environment...")
    root = tk.Tk()
    root.title("DevAI - Autonomous Engineering Workspace")
    root.geometry("1024x720")
    root.minimum_size(800, 600)
    app = DevAIMainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    launch_devai_application()
