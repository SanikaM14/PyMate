"""
controller logic
"""

import sys
from tkinter import messagebox
from src.logic.chess_logic import get_legal_moves_for_square, make_move, is_checkmate, is_stalemate, to_san
from src.gui.gui_promotion import PromotionDialog
from src.gui.gui_state_helpers import save_state_snapshot, restore_state_snapshot

def handle_square_clicked(gui, r, c):
    """click square"""
    if gui.game_over:
        return
    piece = gui.board[r][c]
    if (r, c) in gui.legal_dests:
        from_r, from_c = gui.selected_sq
        moving_piece = gui.board[from_r][from_c]
        if moving_piece['type'] == 'p' and (r == 0 if gui.turn == 'w' else r == 7):
            PromotionDialog(gui, gui.turn, lambda promo: handle_complete_move(gui, from_r, from_c, r, c, promo))
        else:
            handle_complete_move(gui, from_r, from_c, r, c, None)
        return
        
    if piece and piece['color'] == gui.turn:
        gui.selected_sq = (r, c)
        legal = get_legal_moves_for_square(gui.board, r, c, gui.turn, gui.last_move, gui.castling_rights)
        gui.legal_dests = [m['to'] for m in legal]
    else:
        gui.selected_sq = None
        gui.legal_dests = []
    gui.redraw()

def handle_complete_move(gui, from_r, from_c, to_r, to_c, promotion=None):
    """complete move"""
    legal = get_legal_moves_for_square(gui.board, from_r, from_c, gui.turn, gui.last_move, gui.castling_rights)
    selected_move = next((m for m in legal if m['to'] == (to_r, to_c) and m['promotion'] == promotion), None)
    if not selected_move:
        return
        
    snapshot = save_state_snapshot(gui.board, gui.turn, gui.last_move, gui.castling_rights, gui.move_history_san, gui.clock)
    gui.history_stack.append(snapshot)
    
    san = to_san(gui.board, selected_move, gui.last_move, gui.castling_rights)
    gui.move_history_san.append(san)
    
    make_move(gui.board, selected_move, gui.last_move, gui.castling_rights)
    gui.last_move = selected_move
    gui.turn = 'b' if gui.turn == 'w' else 'w'
    gui.clock.switch_turn()
    gui.selected_sq = None
    gui.legal_dests = []
    
    if is_checkmate(gui.board, gui.turn, gui.last_move, gui.castling_rights):
        gui.game_over = True
        gui.clock.stop()
        winner = "WHITE" if gui.turn == 'b' else "BLACK"
        messagebox.showinfo("Game Over", f"Checkmate! {winner} wins.")
    elif is_stalemate(gui.board, gui.turn, gui.last_move, gui.castling_rights):
        gui.game_over = True
        gui.clock.stop()
        messagebox.showinfo("Game Over", "Stalemate! The game is a draw.")
        
    gui.redraw()

def handle_undo_move(gui):
    """undo move"""
    if not gui.history_stack:
        messagebox.showwarning("Undo", "No moves to undo.")
        return
    snapshot = gui.history_stack.pop()
    gui.board, gui.turn, gui.last_move, gui.castling_rights, gui.move_history_san = restore_state_snapshot(snapshot, gui.clock)
    gui.selected_sq = None
    gui.legal_dests = []
    gui.game_over = False
    gui.redraw()

def handle_restart_game(gui):
    if messagebox.askyesno("Restart", "Are you sure you want to restart?"):
        gui.reset_game()

def handle_confirm_quit(gui):
    if messagebox.askyesno("Quit", "Are you sure you want to exit?"):
        gui.clock.stop()
        gui.destroy()
        sys.exit(0)

def handle_tick_loop(gui):
    """tick loop"""
    if not gui.game_over:
        gui.clock.tick()
        loser = gui.clock.is_flag_fallen()
        if loser:
            gui.game_over = True
            gui.clock.stop()
            winner = "BLACK" if loser == 'w' else "WHITE"
            gui.redraw()
            messagebox.showinfo("Game Over", f"Time Out! {winner} wins because {loser.upper()}'s clock expired.")
            return
    w_clock_str = gui.clock.get_time_string('w')
    b_clock_str = gui.clock.get_time_string('b')
    gui.hud_frame.w_clock_lbl.configure(text=f"White Clock: {w_clock_str}")
    gui.hud_frame.b_clock_lbl.configure(text=f"Black Clock: {b_clock_str}")
    gui.after(50, lambda: handle_tick_loop(gui))
