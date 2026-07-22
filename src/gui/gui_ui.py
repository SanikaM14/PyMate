"""
ui frame
"""

import customtkinter
from src.logic.chess_logic import create_initial_board, is_checkmate, is_stalemate, is_check
from src.logic.clock import ChessClock
from src.gui.gui_board import BoardFrame
from src.gui.gui_hud import HUDFrame
from src.gui.gui_controller import (
    handle_square_clicked, handle_undo_move, handle_restart_game,
    handle_confirm_quit, handle_tick_loop
)

class ChessGUI(customtkinter.CTk):
    """gui window"""
    def __init__(self, starting_minutes=10):
        super().__init__()
        self.title("Chess in Python (CustomTkinter GUI)")
        self.geometry("960x640")
        self.resizable(False, False)
        
        self.starting_minutes = starting_minutes
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0, minsize=320)
        self.grid_rowconfigure(0, weight=1)
        
        self.board_frame = BoardFrame(self, self.square_clicked)
        self.board_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        self.hud_frame = HUDFrame(self, self.undo_move, self.restart_game, self.confirm_quit)
        self.hud_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        
        self.reset_game()
        self.protocol("WM_DELETE_WINDOW", self.confirm_quit)
        self.tick_loop()
        
    def reset_game(self):
        """reset game"""
        self.board = create_initial_board()
        self.turn = 'w'
        self.last_move = None
        self.castling_rights = {'w': {'K': True, 'Q': True}, 'b': {'K': True, 'Q': True}}
        self.move_history_san = []
        self.selected_sq = None
        self.legal_dests = []
        self.history_stack = []
        self.clock = ChessClock(self.starting_minutes)
        self.clock.start()
        self.game_over = False
        self.redraw()
        
    def redraw(self):
        """redraw screen"""
        self.board_frame.redraw(self.board, self.selected_sq, self.last_move, self.legal_dests)
        status_msg = "Normal"
        if is_checkmate(self.board, self.turn, self.last_move, self.castling_rights):
            winner = "BLACK" if self.turn == 'w' else "WHITE"
            status_msg = f"CHECKMATE! {winner} WINS!"
        elif is_stalemate(self.board, self.turn, self.last_move, self.castling_rights):
            status_msg = "STALEMATE! DRAW"
        elif is_check(self.board, self.turn):
            status_msg = "CHECK!"
        self.hud_frame.update_hud(self.turn, self.clock, status_msg, self.move_history_san)
        
    def square_clicked(self, r, c):
        handle_square_clicked(self, r, c)
        
    def undo_move(self):
        handle_undo_move(self)
        
    def restart_game(self):
        handle_restart_game(self)
        
    def confirm_quit(self):
        handle_confirm_quit(self)
        
    def tick_loop(self):
        handle_tick_loop(self)
