# Pong project notes

## Run the game

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the game:

```bash
python pong.py
```

Controls:
- Up arrow: move the right/player paddle up.
- Down arrow: move the right/player paddle down.
- R: restart after the game ends.
- Close the window: quit.

## Verified implementation notes

- The ball moves horizontally and vertically using `ball_speed_x` and
  `ball_speed_y`.
- The ball reverses its vertical direction when it reaches the top or bottom
  boundary. Its position is clamped to the boundary to avoid remaining outside
  the screen.
- Paddle collision reverses horizontal ball direction. The ball is placed just
  outside the paddle after collision to reduce repeated collision detection.
- A ball leaving the left side awards a point to the right/player paddle.
  A ball leaving the right side awards a point to the left/opponent paddle.
- A new serve centers the ball, sets its velocity to zero, and starts a
  countdown. `update_serve()` changes the serve state; `draw_countdown()`
  only renders the countdown.
- The countdown starts on the first game launch and after every non-final
  point. No countdown is drawn or advanced after game over.
- The opponent compares `ball.centery` with `opponent.centery`. It moves
  toward the ball only when the difference exceeds `OPPONENT_DEAD_ZONE`.
- `reset_game()` resets paddle vertical positions using `.centery`, preserving
  their original horizontal positions.
- The game uses global state and functions intentionally, keeping the
  structure close to the original project.

## AI tuning

The current defaults are:
- `OPPONENT_SPEED = 8`
- `OPPONENT_DEAD_ZONE = 10`

Increase `OPPONENT_SPEED` to make the opponent track faster. Reduce it to make
the opponent easier to beat. The dead zone prevents small corrections from
making the paddle jitter.

A faster opponent is not automatically unbeatable: its ability to reach the
ball also depends on ball speed, paddle height, bounce angle, and the ball's
vertical position.