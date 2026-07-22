# Chess GUI in Python

A fully featured, graphical desktop chess game built purely in Python. It includes a custom rules engine without relying on external chess libraries and presents a modern interface using CustomTkinter.

## Tech Stack

* **Language**: Python 3.11+
* **GUI Framework**: CustomTkinter
* **Containerization**: Docker (Debian Slim with X11 forwarding)
* **Architecture**: Separation of game logic and graphical rendering

## Features

* **Complete Rules Engine**: Supports castling, en passant, pawn promotion, check, checkmate, and stalemate detection.
* **Modern Interface**: High-contrast slate and steel blue grid, scalable board layout, and customized controls.
* **Real-time Clocks**: Millisecond-accurate countdown timers for both White and Black sides.
* **Move History**: Live transcript of all moves translated into Standard Algebraic Notation (SAN).
* **Game Controls**: Undo move capability, instant restart, and exit handlers.

## Application Screenshots

Here is a visual overview of how the game works in action:

![Gameplay Screenshot 1](READ/C1.png)
![Gameplay Screenshot 2](READ/C2.png)
![Gameplay Screenshot 3](READ/C3.png)
![Gameplay Screenshot 4](READ/C4.png)
![Gameplay Screenshot 5](READ/C5.png)

## Folder Structure

```
Chess PY/
├── main.py                 # Application entry point
├── Dockerfile              # Container configuration
├── requirements.txt        # Python dependency declarations
├── README.md               # Project documentation
└── src/                    # Main source package
    ├── gui/                # Graphical user interface modules
    │   ├── gui_board.py    # Chessboard grid and piece rendering
    │   ├── gui_controller.py # Event handlers and game loop
    │   ├── gui_hud.py      # Heads-up display, clocks, and history
    │   ├── gui_promotion.py # Pawn promotion modal dialog
    │   ├── gui_state_helpers.py # Snapshot system for undo logic
    │   └── gui_ui.py       # Main window coordinator
    └── logic/              # Core chess rules and validation
        ├── board_setup.py  # Initial state and piece layout
        ├── check_detection.py # Attack maps and check validation
        ├── chess_logic.py  # Centralized API exporter for GUI
        ├── clock.py        # Countdown timer implementation
        ├── game_outcomes.py # Checkmate and stalemate verification
        ├── move_execution.py # Board mutation and rights updating
        ├── move_jumpers.py # Knight, King, and castling paths
        ├── move_pawn.py    # Pawn steps, captures, and en passant
        ├── move_sliding.py # Rook, Bishop, and Queen paths
        ├── pseudo_moves.py # Aggregated pseudo-legal moves router
        └── san_history.py  # Standard Algebraic Notation translator
```

## Local Installation and Execution

1. **Install Dependencies**
   Ensure you have Python installed, then install the required graphical library:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Game**
   Execute the main entry point to start the application:
   ```bash
   python main.py
   ```

## Docker Execution

Running GUI applications inside Docker requires X11 display server access.

### Linux Hosts
1. Allow Docker to access the XServer:
   ```bash
   xhost +local:docker
   ```
2. Build and run the image:
   ```bash
   docker build -t chess-gui .
   docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix chess-gui
   ```

### Windows Hosts (WSL or Docker Desktop)
1. Install an XServer manager such as VcXsrv (Xlaunch).
2. Start the XServer with the following settings:
   * Multiple Windows
   * Display number: 0
   * Start no client
   * Disable Access Control (Important for Docker container connectivity)
3. Identify your Windows host IP address using `ipconfig`.
4. Build and run the image, replacing `<HOST_IP>` with your actual IP address:
   ```bash
   docker build -t chess-gui .
   docker run -it --rm -e DISPLAY=<HOST_IP>:0.0 chess-gui
   ```
