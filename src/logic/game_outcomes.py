"""
game_outcomes.py
Validates legal moves (filtering checks) and checks for checkmate and stalemate.
"""

from src.logic.board_setup import copy_board
from src.logic.check_detection import is_check
from src.logic.pseudo_moves import get_pseudo_legal_moves
from src.logic.move_execution import make_move

def get_legal_moves_for_square(board, row, col, turn, last_move, castling_rights=None):
    """Filters pseudo-legal moves to only return moves that do not leave the mover in check."""
    piece = board[row][col]
    if not piece or piece['color'] != turn:
        return []
        
    pseudo = get_pseudo_legal_moves(board, row, col, last_move, castling_rights)
    legal = []
    
    for mv in pseudo:
        # Simulate the move on a copied board
        temp_board = copy_board(board)
        # Use dummy castling rights to avoid altering actual rights in-place
        dummy_rights = {'w': {'K': True, 'Q': True}, 'b': {'K': True, 'Q': True}}
        make_move(temp_board, mv, last_move, dummy_rights)
        
        if not is_check(temp_board, turn):
            legal.append(mv)
            
    return legal

def has_legal_moves(board, color, last_move, castling_rights):
    """Helper to check if a side has any legal moves remaining."""
    for r in range(8):
        for c in range(8):
            p = board[r][c]
            if p and p['color'] == color:
                if get_legal_moves_for_square(board, r, c, color, last_move, castling_rights):
                    return True
    return False

def is_checkmate(board, color, last_move, castling_rights):
    """Returns True if the specified color is checkmated (in check and has no legal moves)."""
    return is_check(board, color) and not has_legal_moves(board, color, last_move, castling_rights)

def is_stalemate(board, color, last_move, castling_rights):
    """Returns True if the specified color is stalemated (not in check and has no legal moves)."""
    return not is_check(board, color) and not has_legal_moves(board, color, last_move, castling_rights)
