Pong (Python and Pygame)

A single-file Pong game. You play the right paddle with the arrow keys against a computer-controlled opponent on the left. The first player to 5 points wins.

Features

• Player paddle against an AI opponent.
• The ball bounces off the top and bottom walls and off both paddles. After a paddle hit the ball is moved to the paddle's edge, so it cannot get stuck inside a paddle.
• Score display and a 3-2-1 countdown before every serve, including the first one.
• Game-over screen at 5 points, with restart on the R key.
• Speeds and rules are constants at the top of pong.py.

Controls

Key	Action
Up arrow	Move paddle up
Down arrow	Move paddle down
R	Restart after a game ends
Close the window	Quit

Run it

Requires Python 3 and pip. Tested with Python 3.12 and pygame 2.6.1.

git clone https://github.com/mohamedaminehmm/pong_game.git
cd pong_game
python3 -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python pong.py

Settings

These constants are at the top of pong.py:

Constant	Value	Meaning
WIN_SCORE	5	Points needed to win
BALL_START_SPEED	7.25	Ball speed per frame on each axis
PLAYER_SPEED	7	Player paddle speed per frame
OPPONENT_SPEED	6.25	Maximum opponent paddle speed per frame
OPPONENT_DEAD_ZONE	10	Pixels of difference the opponent ignores
COUNTDOWN_SECONDS	2.1	Length of the countdown before a serve

How the opponent works

The opponent compares the center of the ball with the center of its own paddle. It does nothing inside a small dead zone and otherwise moves toward the ball, never faster than OPPONENT_SPEED.

difference = ball.centery - opponent.centery

if abs(difference) <= OPPONENT_DEAD_ZONE:
    return

if difference > 0:
    opponent.centery += min(OPPONENT_SPEED, difference)
else:
    opponent.centery -= min(OPPONENT_SPEED, -difference)

My first version compared the ball against the paddle's edges, which made the opponent trail the ball by about 85 px and miss it in a predictable way. Comparing centers fixed that.

Known limitations

• The opponent is easy to beat.
• The ball always travels at the same 45-degree angle. The bounce does not depend on where the ball hits the paddle.
• There is no sound, no menu and no automated test.
• The game state lives in global variables, so it is not yet a reusable environment for training an AI agent.

Roadmap

• Bounce angle that depends on where the ball hits the paddle, and a ball that speeds up after each hit.
• A fairer opponent (reaction delay and aim error), tuned with an automated bot-versus-bot balance test.
• Sound effects.
• A headless version with reset() and step(action) so a reinforcement-learning agent can learn to play.
• Main menu and a local two-player mode.

Project structure

pong_game/
├── pong.py            # the game
├── requirements.txt   # pygame
├── cheatsheet.md      # project notes
├── LICENSE
├── README.md
└── assets/
    └── pong-demo1.gif # demo used in this README

Credits

The structure of the first version follows Clear Code's pygame Pong tutorial. Added or changed since then: score and win condition, countdown, restart, centered opponent AI with a dead zone, ball clamping at paddles and walls, constants, and a main() entry point.

License

MIT. See LICENSE.