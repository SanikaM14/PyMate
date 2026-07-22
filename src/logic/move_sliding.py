"""
move_sliding.py
Pseudo-legal move generation for sliding pieces (Bishops, Rooks, Queens).
"""

from src.logic.board_setup import is_on_board

def get_sliding_moves(board, row, col, directions):
    """Generates sliding moves along given direction vectors."""
    piece = board[row][col]
    color = piece['color']
    opp_color = 'b' if color == 'w' else 'w'
    moves = []
    
    for dr, dc in directions:
        step = 1
        while True:
            r2, c2 = row + step * dr, col + step * dc
            if not is_on_board(r2, c2):
                break
            target = board[r2][c2]
            if target is None:
                moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
            elif target['color'] == opp_color:
                moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
                break
            else:
                break
            step += 1
            
    return moves

def get_bishop_moves(board, row, col):
    """Generates diagonal moves for a Bishop."""
    return get_sliding_moves(board, row, col, [(-1, -1), (-1, 1), (1, -1), (1, 1)])

def get_rook_moves(board, row, col):
    """Generates orthogonal moves for a Rook."""
    return get_sliding_moves(board, row, col, [(-1, 0), (1, 0), (0, -1), (0, 1)])

def get_queen_moves(board, row, col):
    """Generates diagonal and orthogonal moves for a Queen."""
    dirs = [(-1, -1), (-1, 1), (1, -1), (1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)]
    return get_sliding_moves(board, row, col, dirs)
