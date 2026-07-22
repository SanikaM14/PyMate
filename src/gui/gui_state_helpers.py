"""
gui_state_helpers.py
Saves and restores game state snapshots for undo history support.
"""

import time
from src.logic.chess_logic import copy_board

def save_state_snapshot(board, turn, last_move, castling_rights, move_history_san, clock):
    """Generates a dict copy of the current game state variables."""
    return {
        'board': copy_board(board),
        'turn': turn,
        'last_move': dict(last_move) if last_move else None,
        'castling_rights': {
            'w': dict(castling_rights['w']),
            'b': dict(castling_rights['b'])
        },
        'move_history_san': list(move_history_san),
        'clock_times': dict(clock.time_left),
        'clock_turn': clock.turn,
        'clock_running': clock.running
    }

def restore_state_snapshot(snapshot, clock):
    """Restores board parameters, active turns, and clocks from a snapshot."""
    board = copy_board(snapshot['board'])
    turn = snapshot['turn']
    last_move = dict(snapshot['last_move']) if snapshot['last_move'] else None
    castling_rights = {
        'w': dict(snapshot['castling_rights']['w']),
        'b': dict(snapshot['castling_rights']['b'])
    }
    move_history_san = list(snapshot['move_history_san'])
    clock.time_left = dict(snapshot['clock_times'])
    clock.turn = snapshot['clock_turn']
    clock.running = snapshot['clock_running']
    if clock.running:
        clock.last_tick = time.monotonic()
    return board, turn, last_move, castling_rights, move_history_san
