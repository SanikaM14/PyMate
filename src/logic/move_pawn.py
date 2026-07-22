"""
move_pawn.py
Pawn pseudo-legal move generation, including double-steps and en passant.
"""

from src.logic.board_setup import is_on_board

def get_pawn_moves(board, row, col, last_move):
    """Generates pseudo-legal moves for a pawn at (row, col)."""
    piece = board[row][col]
    color = piece['color']
    opp_color = 'b' if color == 'w' else 'w'
    direction = -1 if color == 'w' else 1
    start_row = 6 if color == 'w' else 1
    promo_row = 0 if color == 'w' else 7
    moves = []
    
    # 1. Single Step Forward
    r2 = row + direction
    if is_on_board(r2, col) and board[r2][col] is None:
        if r2 == promo_row:
            for promo in ['q', 'r', 'b', 'n']:
                moves.append({'from': (row, col), 'to': (r2, col), 'promotion': promo})
        else:
            moves.append({'from': (row, col), 'to': (r2, col), 'promotion': None})
            
        # Double Step Forward
        r3 = row + 2 * direction
        if row == start_row and is_on_board(r3, col) and board[r3][col] is None:
            moves.append({'from': (row, col), 'to': (r3, col), 'promotion': None})
            
    # 2. Diagonal Captures
    for dc in [-1, 1]:
        c2 = col + dc
        r2 = row + direction
        if is_on_board(r2, c2):
            target = board[r2][c2]
            if target and target['color'] == opp_color:
                if r2 == promo_row:
                    for promo in ['q', 'r', 'b', 'n']:
                        moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': promo})
                else:
                    moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
            
            # En Passant Capture
            if last_move:
                last_from = last_move['from']
                last_to = last_move['to']
                last_piece = board[last_to[0]][last_to[1]]
                # Enemy pawn did a double-step, ending up adjacent to us
                if last_piece and last_piece['type'] == 'p' and abs(last_from[0] - last_to[0]) == 2:
                    if last_to[0] == row and last_to[1] == c2:
                        moves.append({'from': (row, col), 'to': (r2, c2), 'promotion': None})
                        
    return moves
