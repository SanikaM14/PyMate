"""
board_setup.py
Initial board setup, deep copying, and boundary lookups.
"""

def create_initial_board():
    """Creates the standard 8x8 starting chess board."""
    board = [[None for _ in range(8)] for _ in range(8)]
    back_rank = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r']
    
    for col, p_type in enumerate(back_rank):
        board[0][col] = {'type': p_type, 'color': 'b'}
        board[7][col] = {'type': p_type, 'color': 'w'}
    for col in range(8):
        board[1][col] = {'type': 'p', 'color': 'b'}
        board[6][col] = {'type': 'p', 'color': 'w'}
        
    return board

def copy_board(board):
    """Returns a deep copy of the board array."""
    return [[(dict(cell) if cell is not None else None) for cell in row] for row in board]

def is_on_board(r, c):
    """Verifies row and column coordinates are within board boundaries."""
    return 0 <= r < 8 and 0 <= c < 8

def get_piece(board, r, c):
    """Safely retrieves a piece from coordinates."""
    if is_on_board(r, c):
        return board[r][c]
    return None
