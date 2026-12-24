# Python Turtle Space Invaders

A classic arcade-style Space Invaders game built in Python using Object-Oriented Programming (OOP) and the `turtle` graphics library.

## Features
- **Smooth Player Controls**: Horizontal movement with left/right keys and continuous firing by holding space.
- **Dynamic Alien Fleet**: Grid movement system that shifts down and reverses direction upon touching screen boundaries.
- **Collision Logic**: Distance-based tracking for bullet impacts and defensive breach conditions.
- **Scoreboard & Game States**: Real-time scoring display with victory and game over screens.

## Project Structure
- `main.py` - Core game loop, event key bindings, and main application execution.
- `player.py` - Player spaceship turtle class and boundary checking.
- `bullet.py` - Single-fire/continuous laser entity logic.
- `alien.py` - Fleet manager controlling the alien grid layout and group movement.
- `scoreboard.py` - Text rendering for score, win, and game over messages.

## How to Run
1. Ensure Python 3.x is installed.
2. Clone this repository.
3. Run `main.py` directly in PyCharm or terminal:
   ```bash
   python main.py