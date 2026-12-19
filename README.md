# 🏓 Pong Game

A classic Pong game developed using **Python and Pygame**. This project recreates the traditional arcade experience with an AI-controlled opponent, ball physics, score tracking, countdowns, and a restart system.

## 🎮 Gameplay Preview

![Pong Game Demo](assets/pong-demo1.gif)

*Gameplay demonstration.*

## ✨ Features

- Classic Pong arcade gameplay.
- AI-controlled opponent that tracks the ball's center.
- Adjustable opponent speed and movement dead zone.
- Ball movement and collision detection.
- Ball bouncing against the top and bottom screen boundaries.
- Automatic score tracking.
- Countdown before the first serve and after each point.
- Game-over screen when a player reaches 5 points.
- Restart functionality without changing the original paddle positions.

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

A dead zone prevents unnecessary small movements and helps the opponent follow the ball smoothly.

### AI Configuration

The opponent's behavior can be adjusted using:

```python
OPPONENT_SPEED = 6.25
OPPONENT_DEAD_ZONE = 10
```

- **OPPONENT_SPEED:** Controls how quickly the opponent moves.
- **OPPONENT_DEAD_ZONE:** Defines how close the paddle must be to the ball's center before it stops moving.

## 🕹️ Controls

| Key | Action |
|---|---|
| ↑ Up Arrow | Move player paddle up |
| ↓ Down Arrow | Move player paddle down |
| R | Restart after game over |
| Close Window | Exit the game |

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd pong
```

### 2. Install Python dependencies

Make sure Python is installed, then install Pygame:

```bash
python -m pip install pygame
```

### 3. Run the game

```bash
python pong.py
```

## 🛠️ Technologies Used

- **Python** – Main programming language.
- **Pygame** – Game development, graphics, animation, and keyboard input.
- **Random** – Randomizes the ball's direction after each countdown.

## 📂 Project Structure

```text
pong/
│
├── pong.py
├── README.md
│
└── assets/
    └── pong-demo.gif
```

## 📐 Game Configuration

The game uses the following main settings:

| Setting | Value |
|---|---:|
| Screen width | 1280 pixels |
| Screen height | 960 pixels |
| Frame rate | 60 FPS |
| Winning score | 5 points |
| Ball size | 30 × 30 pixels |
| Paddle size | 10 × 140 pixels |
| Ball starting speed | 7.25 |
| Player speed | 7 |
| Opponent speed | 6.25 |
| Opponent dead zone | 10 pixels |
| Countdown duration | 2.1 seconds |

## 🎯 Future Improvements

Some ideas for future development:

- Add multiple difficulty levels.
- Add sound effects and background music.
- Implement predictive AI movement.
- Add a main menu.
- Add a two-player game mode.
- Add more visual effects and animations.

## 👨‍💻 About the Project

This project was developed as a programming exercise to explore Python and game development using Pygame.

It helped me practice game loops, keyboard event handling, collision detection, animation, game-state management, and basic AI movement.

