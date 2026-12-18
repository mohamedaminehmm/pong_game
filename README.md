# 🏓 Pong Game – Python & Pygame

A classic Pong arcade game built with **Python and Pygame**, featuring two paddles, ball physics, score tracking, an AI-controlled opponent, countdowns, and a game-over screen.

## 🎮 Game Preview

![Pong Game Demo](assets/pong-demo.gif)

*Gameplay demonstration.*

## ✨ Features

- Classic Pong gameplay.
- AI-controlled opponent that tracks the ball's center.
- Adjustable opponent speed and difficulty.
- Ball collision with paddles and screen boundaries.
- Automatic score tracking.
- First-serve and after-score countdown.
- Game-over screen when a player reaches 5 points.
- Restart functionality using the R key.

## 🧠 Opponent AI

The opponent uses the difference between the ball's center and the paddle's center to determine its movement.

```python
difference = ball.centery - opponent.centery

if abs(difference) <= OPPONENT_DEAD_ZONE:
    return

if difference > 0:
    opponent.centery += min(OPPONENT_SPEED, difference)
else:
    opponent.centery -= min(OPPONENT_SPEED, -difference)
```

This prevents the opponent from constantly chasing the ball's edge and reduces unnecessary movement.

The AI can be adjusted using:

```python
OPPONENT_SPEED = 8
OPPONENT_DEAD_ZONE = 10
```

## 🕹️ Controls

| Key | Action |
|---|---|
| ↑ Up Arrow | Move paddle up |
| ↓ Down Arrow | Move paddle down |
| R | Restart after game over |
| Close Window | Exit game |

## 🛠️ Technologies

- Python
- Pygame
- Random module
- Object collision detection using `pygame.Rect`

## 📁 Project Structure

```text
pong-project/
│
├── pong_fixed.py
├── requirements.txt
├── test_bot.py
├── NOTES.md
├── README.md
│
└── assets/
    └── pong-demo.gif
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd pong-project
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Run the game

```bash
python pong_fixed.py
```

## 🧪 Testing

The project includes a simplified bot-versus-bot simulation to evaluate opponent tracking.

Run:

```bash
python test_bot.py
```

The test simulates 500 rallies and checks whether the opponent successfully tracks and returns the ball.

## 🎯 Future Improvements

- Add difficulty levels.
- Add sound effects.
- Improve AI behavior with predictive ball tracking.
- Add a main menu.
- Add additional game modes.
- Add a local two-player mode.

## 👨‍💻 About

This project was developed as a Python programming project to practice game development, collision detection, animation, event handling, and basic AI behavior.

