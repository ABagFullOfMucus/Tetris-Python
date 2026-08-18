# Python Tetris

A classic **Tetris** game built with Python and Pygame.

> [!IMPORTANT]
> **This project is NOT my original work.**
>
> The code in this repository was implemented by following a tutorial from the YouTube channel **Programming with Nick**. This repository exists for **educational/personal learning purposes only** — I created it on my way to learning programming, and I am **not** claiming the code as my own.

---

## Credits & Attribution

| | |
|---|---|
| **Original author** | [Programming with Nick](https://www.youtube.com/@programmingwithnick) |
| **Tutorial video** | [Python Tetris (Pygame)](https://www.youtube.com/watch?v=nF_crEtmpBo&t=56s) |

**Please support the original creator** — all credit for the game implementation, mechanics, and sounds belongs to them. If you like this project, go check out Programming with Nick's channel.

---

## What This Is

This is a simple but complete Tetris implementation in Python using the Pygame library:

- A playable 10×20 board
- All 7 standard Tetris shapes: I, J, L, O, S, T, Z
- Block rotation and standard movement (left / right / down)
- Next block preview
- Score system (line clears + soft-drop points)
- Game over / restart flow
- Sound effects (rotate, line clear) and background music

## Requirements

- Python 3.x
- Pygame (see `requirements.txt`)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the game

From the project folder, run:

```bash
python main.py
```

## Controls

| Key | Action |
|---|---|
| `←` / `→` | Move block left / right |
| `↓` | Soft drop (move down + 1 point) |
| `↑` | Rotate block |
| *(press any key)* | Restart after game over |

## Audio Assets — Copyright Notice

> [!WARNING]
> **The music file (`Sounds/music.mp3`) is copyrighted.**
>
> I downloaded this file from a website that claimed it comes from the original Tetris game. I do **not** own this file, and I likely do **not** have permission to distribute it. It is included here **only for personal educational use** of this project.
>
> The sound effects (`Sounds/rotate.ogg`, `Sounds/clear.ogg`) come from the tutorial's implementation, credited to **Programming with Nick**.

**If you plan to share or redistribute this project, you should remove `Sounds/music.mp3` first, or replace it with music you have the rights to use.**

---

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Entry point — game loop, input handling, UI drawing |
| `game.py` | Game logic — spawning, movement, locking, scoring |
| `block.py` | Base `Block` class (movement, rotation, drawing) |
| `blocks.py` | The 7 concrete Tetris shapes (I, J, L, O, S, T, Z) |
| `grid.py` | Grid board — collision, row clearing, drawing |
| `position.py` | Position (row/column) helper class |
| `colors.py` | Color palette used across the game |

---

## Usage Notes for Others

This project exists for **personal educational use only**.

If you are someone else looking at this code:

- The **original code credit** goes entirely to **Programming with Nick** (links above).
- I do **not** claim ownership of the original code — I only followed the tutorial to practice programming.
- Before reusing, modifying, redistributing, or using this code commercially, please contact the **original author** for their permission and licensing terms.

See the [NOTICE](NOTICE.md) file for full terms.

---

*Created for learning purposes. All credits for the original game implementation belong to [Programming with Nick](https://www.youtube.com/@programmingwithnick).*
