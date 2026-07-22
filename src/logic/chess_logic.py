"""
chess_logic.py
Unified entry point re-exporting modules for board setups, movements, checks,
move applications, and SAN formatting.
"""

from src.logic.board_setup import create_initial_board, copy_board
from src.logic.game_outcomes import get_legal_moves_for_square, is_checkmate, is_stalemate
from src.logic.check_detection import is_check
from src.logic.move_execution import make_move
from src.logic.san_history import to_san
