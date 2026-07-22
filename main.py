"""
main.py
Main entry point for the graphical CustomTkinter chess game.
Handles dependency checks, game clock selection popup, and launches the GUI.
"""

import sys
import tkinter as tk
from tkinter import messagebox

# 1. Check for CustomTkinter Dependency
try:
    import customtkinter
except ImportError:
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror(
        "Dependency Missing",
        "The third-party library 'customtkinter' is required to run the GUI.\n\n"
        "Please install it in your terminal by running:\n"
        "pip install customtkinter"
    )
    root.destroy()
    sys.exit(1)

from src.gui.gui_ui import ChessGUI

def main():
    customtkinter.set_appearance_mode("dark")
    customtkinter.set_default_color_theme("blue")
    
    temp_root = customtkinter.CTk()
    temp_root.withdraw()
    
    starting_minutes = 10
    
    while True:
        dialog = customtkinter.CTkInputDialog(
            text="Enter starting minutes per side (3-180, default 10):",
            title="Time Control"
        )
        input_val = dialog.get_input()
        
        if input_val is None:
            starting_minutes = 10
            break
            
        val = input_val.strip()
        if not val:
            starting_minutes = 10
            break
            
        try:
            mins = int(val)
            if 3 <= mins <= 180:
                starting_minutes = mins
                break
            else:
                messagebox.showwarning(
                    "Invalid Input", 
                    "Clocks must be set between 3 and 180 minutes."
                )
        except ValueError:
            messagebox.showwarning(
                "Invalid Input", 
                "Please enter a valid whole number."
            )
            
    temp_root.destroy()
    
    # Launch main app GUI
    app = ChessGUI(starting_minutes=starting_minutes)
    app.mainloop()

if __name__ == "__main__":
    main()
