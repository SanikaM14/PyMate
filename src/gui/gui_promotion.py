"""
gui_promotion.py
Pawn promotion modal dialog widget.
"""

import os
import customtkinter

class PromotionDialog(customtkinter.CTkToplevel):
    """Modal dialog prompting the player to choose their pawn promotion piece."""
    def __init__(self, parent, color, callback):
        super().__init__(parent)
        self.title("Pawn Promotion")
        self.geometry("340x160")
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        
        # Center dialog relative to main window
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        self.geometry(f"+{parent_x + 150}+{parent_y + 150}")
        
        self.callback = callback
        
        glyphs = {
            'w': {'q': '♕ Queen', 'r': '♖ Rook', 'b': '♗ Bishop', 'n': '♘ Knight'},
            'b': {'q': '♛ Queen', 'r': '♜ Rook', 'b': '♝ Bishop', 'n': '♞ Knight'}
        }
        
        label = customtkinter.CTkLabel(
            self, 
            text="Select promotion piece:", 
            font=("Helvetica", 14, "bold")
        )
        label.pack(pady=15)
        
        button_frame = customtkinter.CTkFrame(self)
        button_frame.pack(pady=10)
        
        for p_type in ['q', 'r', 'b', 'n']:
            btn = customtkinter.CTkButton(
                button_frame, 
                text=glyphs[color][p_type], 
                width=75,
                font=("Helvetica", 12, "bold"),
                command=lambda pt=p_type: self.select(pt)
            )
            btn.pack(side="left", padx=5)
            
        # Prevent exit without selection
        self.protocol("WM_DELETE_WINDOW", lambda: None)

    def select(self, piece_type):
        self.callback(piece_type)
        self.destroy()
