"""
san_history.py
Generates Standard Algebraic Notation (SAN) for moves.
"""

from src.logic.board_setup import copy_board
from src.logic.check_detection import is_check
from src.logic.move_execution import make_move

def to_san(board, move, last_move, castling_rights):
    """Translates a validated move into Standard Algebraic Notation (SAN)."""
    # Import locally to avoid circular dependency
    from src.logic.game_outcomes import is_checkmate, get_legal_moves_for_square
    
    r1, c1 = move['from']
    r2, c2 = move['to']
    piece = board[r1][c1]
    
    if not piece:
        return ""
        
    color = piece['color']
    p_type = piece['type']
    opp_color = 'b' if color == 'w' else 'w'
    
    # 1. Castling Checks
    if p_type == 'k' and abs(c1 - c2) == 2:
        san = "O-O" if c2 == 6 else "O-O-O"
    else:
        files = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
        ranks = ['8', '7', '6', '5', '4', '3', '2', '1']
        dest_sq = files[c2] + ranks[r2]
        
        is_capture = board[r2][c2] is not None or (p_type == 'p' and c1 != c2)
        piece_prefix = ""
        
        if p_type != 'p':
            piece_prefix = p_type.upper()
            
            # Disambiguation check: other pieces of the same type that can reach dest_sq
            sharers = []
            for r in range(8):
                for c in range(8):
                    if r == r1 and c == c1:
                        continue
                    p_other = board[r][c]
                    if p_other and p_other['color'] == color and p_other['type'] == p_type:
                        other_legals = get_legal_moves_for_square(board, r, c, color, last_move, castling_rights)
                        if any(m['to'] == (r2, c2) for m in other_legals):
                            sharers.append((r, c))
                            
            if sharers:
                same_file = any(c == c1 for _, c in sharers)
                same_rank = any(r == r1 for r, _ in sharers)
                if not same_file:
                    piece_prefix += files[c1]
                elif not same_rank:
                    piece_prefix += ranks[r1]
                else:
                    piece_prefix += files[c1] + ranks[r1]
        else:
            if is_capture:
                piece_prefix = files[c1]
                
        capture_indicator = "x" if is_capture else ""
        promo_suffix = f"={move['promotion'].upper()}" if move.get('promotion') else ""
        
        san = f"{piece_prefix}{capture_indicator}{dest_sq}{promo_suffix}"

    # 2. Append Check (+) or Checkmate (#)
    temp_board = copy_board(board)
    dummy_rights = {'w': {'K': True, 'Q': True}, 'b': {'K': True, 'Q': True}}
    make_move(temp_board, move, last_move, dummy_rights)
    
    if is_checkmate(temp_board, opp_color, move, castling_rights):
        san += "#"
    elif is_check(temp_board, opp_color):
        san += "+"
        
    return san
