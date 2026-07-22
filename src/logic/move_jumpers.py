"""
move_jumpers.py
Pseudo-legal move generation for jumping pieces (Knights, Kings, and Castling).
"""

from src.logic.board_setup import is_on_board
from src.logic.check_detection import is_check, is_square_attacked

def get_knight_moves(board, row, col):
    """Generates pseudo-legal moves for a Knight."""
    piece = board[row][col]
    color = piece['color']
    opp_color = 'b' if color == 'w' else 'w'
    moves = []
    
    offsets = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
               (1, -2), (1, 2), (2, -1), (2, 1)]
    for dr, dc in offsets:
        r2, c2 = row + dr, col + dc
        if is_on_board(r2, c2):
            target = board[r2][c2]
            if target is None or target['color'] == opp_color:
                moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
                
    return moves

def get_king_moves(board, row, col, castling_rights):
    """Generates pseudo-legal moves for a King, including castling."""
    piece = board[row][col]
    color = piece['color']
    opp_color = 'b' if color == 'w' else 'w'
    moves = []
    
    # Standard steps
    dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for dr, dc in dirs:
        r2, c2 = row + dr, col + dc
        if is_on_board(r2, c2):
            target = board[r2][c2]
            if target is None or target['color'] == opp_color:
                moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
                
    # Castling moves
    if castling_rights and color in castling_rights:
        r_idx = 7 if color == 'w' else 0
        if row == r_idx and col == 4:
            # Kingside Castling
            if castling_rights[color].get('K', False):
                if board[r_idx][5] is None and board[r_idx][6] is None:
                    if not is_check(board, color):
                        if not is_square_attacked(board, r_idx, 5, opp_color) and \
                           not is_square_attacked(board, r_idx, 6, opp_color):
                            moves.append({'from': (row, col), 'to': (r_idx, 6), 'promotion': None})
                            
            # Queenside Castling
            if castling_rights[color].get('Q', False):
                if board[r_idx][1] is None and board[r_idx][2] is None and board[r_idx][3] is None:
                    if not is_check(board, color):
                        if not is_square_attacked(board, r_idx, 3, opp_color) and \
                           not is_square_attacked(board, r_idx, 2, opp_color):
                            moves.append({'from': (row, col), 'to': (r_idx, 2), 'promotion': None})
                            
    return moves
