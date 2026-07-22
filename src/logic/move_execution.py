"""
move_execution.py
Executes a move in-place on the board and updates castling rights.
"""

def make_move(board, move, last_move, castling_rights=None):
    """Executes the move on the board array in-place, updating castling rights."""
    r1, c1 = move['from']
    r2, c2 = move['to']
    piece = board[r1][c1]
    if not piece:
        return
        
    color = piece['color']
    p_type = piece['type']
    
    # 1. En Passant Capture
    if p_type == 'p' and c1 != c2 and board[r2][c2] is None:
        board[r1][c2] = None

    # 2. Castling Moves (Rook translocation)
    if p_type == 'k' and abs(c1 - c2) == 2:
        r_idx = 7 if color == 'w' else 0
        if c2 == 6: # Kingside
            board[r_idx][5] = board[r_idx][7]
            board[r_idx][7] = None
        elif c2 == 2: # Queenside
            board[r_idx][3] = board[r_idx][0]
            board[r_idx][0] = None

    # 3. Apply the Piece Move / Promotion
    if move.get('promotion'):
        board[r2][c2] = {'type': move['promotion'], 'color': color}
    else:
        board[r2][c2] = piece
    board[r1][c1] = None

    # 4. Update Castling Rights (if king/rooks move or get captured)
    if castling_rights:
        if p_type == 'k':
            castling_rights[color]['K'] = False
            castling_rights[color]['Q'] = False
        elif p_type == 'r':
            r_idx = 7 if color == 'w' else 0
            if r1 == r_idx:
                if c1 == 7:
                    castling_rights[color]['K'] = False
                elif c1 == 0:
                    castling_rights[color]['Q'] = False

        # If rook is captured on starting square, lose that side's castling right
        opp_color = 'b' if color == 'w' else 'w'
        opp_r_idx = 0 if color == 'w' else 7
        if r2 == opp_r_idx:
            if c2 == 7:
                castling_rights[opp_color]['K'] = False
            elif c2 == 0:
                castling_rights[opp_color]['Q'] = False
