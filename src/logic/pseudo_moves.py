"""
pseudo_moves.py
Aggregates pseudo-legal moves for any chess piece on the board.
"""

from src.logic.move_pawn import get_pawn_moves
from src.logic.move_sliding import get_bishop_moves, get_rook_moves, get_queen_moves
from src.logic.move_jumpers import get_knight_moves, get_king_moves

def get_pseudo_legal_moves(board, row, col, last_move, castling_rights):
    """Retrieves all pseudo-legal moves for the piece at (row, col)."""
    piece = board[row][col]
    if not piece:
        return []
        
    p_type = piece['type']
    if p_type == 'p':
        return get_pawn_moves(board, row, col, last_move)
    elif p_type == 'n':
        return get_knight_moves(board, row, col)
    elif p_type == 'b':
        return get_bishop_moves(board, row, col)
    elif p_type == 'r':
        return get_rook_moves(board, row, col)
    elif p_type == 'q':
        return get_queen_moves(board, row, col)
    elif p_type == 'k':
        return get_king_moves(board, row, col, castling_rights)
        
    return []
