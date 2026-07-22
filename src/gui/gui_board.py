"""
board frame
"""

import os
import customtkinter

# style constants
COLOR_LIGHT_SQ = "#A0B0BE"     # light slate
COLOR_DARK_SQ = "#4A607A"      # steel blue
COLOR_SELECTED = "#5C8A6A"     # selection green
COLOR_CAPTURE = "#C0504D"      # capture red
COLOR_LEGAL_TINT = "#70A090"   # move teal
COLOR_LAST_MOVE = "#B59E5B"    # gold move

FONT_FAMILY = "Segoe UI Symbol" if os.name == "nt" else "Helvetica"

class BoardFrame(customtkinter.CTkFrame):
    """board class"""
    def __init__(self, parent, click_callback):
        super().__init__(parent)
        self.click_callback = click_callback
        self.squares = {}
        self.setup_widgets()
        
    def setup_widgets(self):
        """setup board"""
        self.grid_columnconfigure(0, weight=0, minsize=30)
        for c in range(1, 9):
            self.grid_columnconfigure(c, weight=1)
        for r in range(8):
            self.grid_rowconfigure(r, weight=1)
        self.grid_rowconfigure(8, weight=0, minsize=30)
        
        # rank labels
        for r in range(8):
            lbl = customtkinter.CTkLabel(self, text=str(8 - r), font=("Helvetica", 14, "bold"), text_color="gray")
            lbl.grid(row=r, column=0, sticky="nsew")
            
        # file labels
        for c in range(8):
            lbl = customtkinter.CTkLabel(self, text=chr(ord('a') + c), font=("Helvetica", 14, "bold"), text_color="gray")
            lbl.grid(row=8, column=c+1, sticky="nsew")
            
        # board buttons
        for r in range(8):
            for c in range(8):
                is_light = (r + c) % 2 == 0
                bg = COLOR_LIGHT_SQ if is_light else COLOR_DARK_SQ
                
                btn = customtkinter.CTkButton(
                    self,
                    text=" ",
                    width=60,
                    height=60,
                    corner_radius=0,
                    border_width=0,
                    fg_color=bg,
                    hover_color=bg,
                    text_color="#141414",
                    font=(FONT_FAMILY, 38),
                    command=lambda row=r, col=c: self.click_callback(row, col)
                )
                btn.grid(row=r, column=c+1, sticky="nsew", padx=0, pady=0)
                self.squares[(r, c)] = btn
                
    def redraw(self, board, selected_sq, last_move, legal_dests):
        """redraw board"""
        glyphs = {
            'w': {'p': '♙', 'n': '♘', 'b': '♗', 'r': '♖', 'q': '♕', 'k': '♔'},
            'b': {'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'}
        }
        
        for r in range(8):
            for c in range(8):
                btn = self.squares[(r, c)]
                is_light = (r + c) % 2 == 0
                bg = COLOR_LIGHT_SQ if is_light else COLOR_DARK_SQ
                
                # highlight squares
                if selected_sq and (r, c) == selected_sq:
                    bg = COLOR_SELECTED
                elif last_move and ((r, c) == last_move['from'] or (r, c) == last_move['to']):
                    bg = COLOR_LAST_MOVE
                elif (r, c) in legal_dests:
                    bg = COLOR_CAPTURE if board[r][c] is not None else COLOR_LEGAL_TINT
                    
                btn.configure(fg_color=bg, hover_color=bg)
                
                # place pieces
                piece = board[r][c]
                if piece:
                    glyph = glyphs[piece['color']][piece['type']]
                    text_color = "#F0F0F0" if piece['color'] == 'w' else "#1A1A1A"
                    btn.configure(text=glyph, text_color=text_color)
                else:
                    if (r, c) in legal_dests:
                        btn.configure(text="•", text_color="#2E4053")
                    else:
                        btn.configure(text=" ")
