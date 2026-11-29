# Tic-Tac-Toe AI

**Author:** Kyaw Linn Khant

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python)
![Pygame](https://img.shields.io/badge/Pygame-Game-444444?style=flat-square)
![NumPy](https://img.shields.io/badge/NumPy-Board-013243?style=flat-square&logo=numpy)

A Pygame tic-tac-toe game against a computer opponent with five difficulty levels, from purely random moves up to a minimax search with alpha-beta pruning that cannot be beaten.

---

## Files

| File | Description |
|------|-------------|
| `tttoe.py` | Full game: welcome screen, name entry, marker choice, difficulty slider, background music and sound effects with a mute button, scoreboard and post-game screen |
| `ttt.py` | Earlier version of the game, with its own minimax AI |

## The AI

The difficulty slider snaps to 0, 25, 50, 75 or 100% (keys 1 to 5 also work):

| Level | How the AI picks a move |
|-------|-------------------------|
| 0% | A random empty square |
| 25% | Random 75% of the time; otherwise wins or blocks if it can |
| 50% | Always wins or blocks if it can, otherwise random |
| 75% | Wins or blocks if it can, otherwise minimax to depth 7 |
| 100% | Wins or blocks if it can, otherwise full minimax to depth 9 |

Minimax uses alpha-beta pruning and scores positions by depth, so the AI prefers faster wins and slower losses.

## Running

```bash
pip install pygame numpy
python tttoe.py
```

The game loads its fonts, icons and sounds from absolute paths on the original machine (`/Users/kyawlinnkhant/Downloads/mini project/...`). These assets are not in the repo, so edit `FONT_PATH`, `MUSIC_PATH`, the sound paths and the speaker icon paths near the top of `tttoe.py` (and `custom_font_path` in `ttt.py`) to point at your own files before running.
