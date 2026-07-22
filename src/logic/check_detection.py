"""
check_detection.py
Checks if squares are attacked and if the king is currently in check.
"""

from src.logic.board_setup import get_piece, is_on_board

def is_square_attacked(board, row, col, attacker_color):
    """Checks if the square at (row, col) is attacked by attacker_color."""
    # 1. Knight attacks
    knight_offsets = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                      (1, -2), (1, 2), (2, -1), (2, 1)]
    for dr, dc in knight_offsets:
        p = get_piece(board, row + dr, col + dc)
        if p and p['color'] == attacker_color and p['type'] == 'n':
            return True
            
    # 2. King attacks
    king_offsets = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for dr, dc in king_offsets:
        p = get_piece(board, row + dr, col + dc)
        if p and p['color'] == attacker_color and p['type'] == 'k':
            return True

    # 3. Pawn attacks
    pawn_row_offset = 1 if attacker_color == 'w' else -1
    for dc in [-1, 1]:
        p = get_piece(board, row + pawn_row_offset, col + dc)
        if p and p['color'] == attacker_color and p['type'] == 'p':
            return True

    # 4. Diagonal sliders (Bishop & Queen)
    diag_dirs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dr, dc in diag_dirs:
        step = 1
        while True:
            r2, c2 = row + step * dr, col + step * dc
            if not is_on_board(r2, c2):
                break
            p = board[r2][c2]
            if p:
                if p['color'] == attacker_color and p['type'] in ('b', 'q'):
                    return True
                break
            step += 1

    # 5. Orthogonal sliders (Rook & Queen)
    ortho_dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in ortho_dirs:
        step = 1
        while True:
            r2, c2 = row + step * dr, col + step * dc
            if not is_on_board(r2, c2):
                break
            p = board[r2][c2]
            if p:
                if p['color'] == attacker_color and p['type'] in ('r', 'q'):
                    return True
                break
            step += 1

    return False

def is_check(board, color):
    """Checks if the king of the specified color is in check."""
    king_pos = None
    for r in range(8):
        for c in range(8):
            p = board[r][c]
            if p and p['type'] == 'k' and p['color'] == color:
                king_pos = (r, c)
                break
        if king_pos:
            break
            
    if not king_pos:
        return False
        
    attacker_color = 'b' if color == 'w' else 'w'
    return is_square_attacked(board, king_pos[0], king_pos[1], attacker_color)
