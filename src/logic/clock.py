"""
clock.py
Chess clock countdown timers for White and Black using time.monotonic().
Clamps starting minutes between 3 and 180.
"""

import time

class ChessClock:
    def __init__(self, starting_minutes=10):
        # Clamp starting minutes between 3 and 180
        clamped_minutes = max(3, min(180, starting_minutes))
        self.time_left = {
            'w': clamped_minutes * 60 * 1000,  # Milliseconds
            'b': clamped_minutes * 60 * 1000
        }
        self.turn = 'w'
        self.running = False
        self.last_tick = None

    def start(self):
        """Starts the clock."""
        if not self.running:
            self.running = True
            self.last_tick = time.monotonic()

    def stop(self):
        """Pauses the clock, updating time before pausing."""
        if self.running:
            self.tick()
            self.running = False

    def tick(self):
        """Calculates elapsed time since last tick and decrements the active side."""
        if not self.running:
            return
            
        now = time.monotonic()
        elapsed_sec = now - self.last_tick
        self.last_tick = now
        
        elapsed_ms = int(elapsed_sec * 1000)
        self.time_left[self.turn] -= elapsed_ms
        
        if self.time_left[self.turn] < 0:
            self.time_left[self.turn] = 0

    def switch_turn(self):
        """Ticks the current player, switches active turn, and resets tick reference."""
        self.tick()
        self.turn = 'b' if self.turn == 'w' else 'w'
        if self.running:
            self.last_tick = time.monotonic()

    def is_flag_fallen(self):
        """Returns the color ('w' or 'b') whose time ran out, or None if both have time."""
        # Tick first to make sure current time is reflected
        self.tick()
        if self.time_left['w'] <= 0:
            return 'w'
        if self.time_left['b'] <= 0:
            return 'b'
        return None

    def get_time_string(self, color):
        """Returns the time formatted as mm:ss."""
        ms = self.time_left[color]
        total_sec = ms // 1000
        mins = total_sec // 60
        secs = total_sec % 60
        return f"{mins:02d}:{secs:02d}"
