"""
gui_hud.py
CustomTkinter HUDFrame widget for control panel and timers feedback.
"""

import customtkinter

class HUDFrame(customtkinter.CTkFrame):
    """Contains information grids, scrollable moves list, timers, and buttons."""
    def __init__(self, parent, undo_callback, restart_callback, quit_callback):
        super().__init__(parent, corner_radius=10)
        self.undo_callback = undo_callback
        self.restart_callback = restart_callback
        self.quit_callback = quit_callback
        self.setup_widgets()
        
    def setup_widgets(self):
        """Initializes HUD labels, clocks, text lists, and button setups."""
        self.title_lbl = customtkinter.CTkLabel(self, text="TERMINAL CHESS", font=("Helvetica", 18, "bold"))
        self.title_lbl.pack(pady=15)
        
        self.turn_lbl = customtkinter.CTkLabel(self, text="WHITE TO MOVE", font=("Helvetica", 16, "bold"))
        self.turn_lbl.pack(pady=5)
        
        self.clock_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.clock_frame.pack(pady=15, fill="x", padx=15)
        
        self.w_clock_lbl = customtkinter.CTkLabel(self.clock_frame, text="White Clock: 10:00", font=("Helvetica", 14, "bold"))
        self.w_clock_lbl.pack(anchor="w", pady=2)
        self.b_clock_lbl = customtkinter.CTkLabel(self.clock_frame, text="Black Clock: 10:00", font=("Helvetica", 14, "bold"))
        self.b_clock_lbl.pack(anchor="w", pady=2)
        
        self.status_lbl = customtkinter.CTkLabel(self, text="Status: Normal", font=("Helvetica", 13, "bold"), text_color="gray")
        self.status_lbl.pack(pady=5)
        
        self.history_lbl = customtkinter.CTkLabel(self, text="Move History:", font=("Helvetica", 12, "bold"))
        self.history_lbl.pack(anchor="w", padx=20, pady=(10, 2))
        
        self.history_txt = customtkinter.CTkTextbox(self, height=200, width=280, font=("Courier", 12))
        self.history_txt.pack(padx=20, pady=5)
        self.history_txt.configure(state="disabled")
        
        self.btn_frame = customtkinter.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=20, fill="x", side="bottom")
        
        self.undo_btn = customtkinter.CTkButton(self.btn_frame, text="Undo", width=80, command=self.undo_callback)
        self.undo_btn.pack(side="left", padx=10, expand=True)
        self.restart_btn = customtkinter.CTkButton(self.btn_frame, text="Restart", width=80, command=self.restart_callback)
        self.restart_btn.pack(side="left", padx=10, expand=True)
        self.quit_btn = customtkinter.CTkButton(self.btn_frame, text="Quit", width=80, fg_color="#943126", hover_color="#7B241C", command=self.quit_callback)
        self.quit_btn.pack(side="left", padx=10, expand=True)
        
    def update_hud(self, turn, clock, status_msg, move_history_san):
        """Updates text values and highlights for the HUD labels and text box."""
        turn_str = "WHITE TO MOVE" if turn == 'w' else "BLACK TO MOVE"
        self.turn_lbl.configure(text=turn_str)
        
        w_clock_str = clock.get_time_string('w')
        b_clock_str = clock.get_time_string('b')
        self.w_clock_lbl.configure(text=f"White Clock: {w_clock_str}")
        self.b_clock_lbl.configure(text=f"Black Clock: {b_clock_str}")
        
        if turn == 'w':
            self.w_clock_lbl.configure(text_color="#2ECC71", text=f"White Clock: {w_clock_str} (active)")
            self.b_clock_lbl.configure(text_color="gray", text=f"Black Clock: {b_clock_str}")
        else:
            self.w_clock_lbl.configure(text_color="gray", text=f"White Clock: {w_clock_str}")
            self.b_clock_lbl.configure(text_color="#2ECC71", text=f"Black Clock: {b_clock_str} (active)")
            
        self.status_lbl.configure(text=f"Status: {status_msg}")
        if "CHECKMATE" in status_msg or "CHECK" in status_msg:
            self.status_lbl.configure(text_color="#EC7063")
        elif "STALEMATE" in status_msg:
            self.status_lbl.configure(text_color="#F39C12")
        else:
            self.status_lbl.configure(text_color="gray")
            
        self.history_txt.configure(state="normal")
        self.history_txt.delete("1.0", "end")
        history_str = ""
        for i in range(0, len(move_history_san), 2):
            w_mv = move_history_san[i]
            b_mv = move_history_san[i+1] if i+1 < len(move_history_san) else ""
            history_str += f"{i//2 + 1:2d}. {w_mv:<7} {b_mv:<7}\n"
        self.history_txt.insert("1.0", history_str)
        self.history_txt.configure(state="disabled")
        self.history_txt.see("end")
