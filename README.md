# Old Maid

A two-player Python card game played on one shared terminal. Draw cards and discard matching pairs. The player left with the unpaired queen loses.

## Setup and run

You need Git, Python 3, and a terminal with the `clear` command, such as Terminal on macOS or a Linux terminal. The game uses only the Python standard library.

Open a terminal and run these commands:

```bash
git clone https://github.com/duruakan-11/old_maid.git
cd old_maid
python3 main.py
```

## How to play

1. The game removes the queen of clubs, shuffles the remaining 51 cards, and deals them to both players.
2. Pass the terminal to the player named on screen. The other player looks away while the active player presses Enter and views their hand.
3. Each player can discard pairs from their starting hand. Type `y` and enter two card numbers of the same rank, such as two kings. Type `n` when finished. Use the updated card numbers after each discard.
4. Player 2 draws first. On your turn, enter a number from the opponent's face-down cards, then discard any pairs you find. If the opponent has no cards, skip the draw and check your hand for pairs.
5. Pass the terminal when prompted. The game alternates turns until only one card remains. The player holding that queen loses.

## Project files

- [main.py](main.py) runs the game and handles turns, draws, and discards.
- [cards.py](cards.py) defines the standard and smaller test card sets.
- [Eisenhower matrix](Eisenhower%20Matrix.pdf) and [game flowchart](Old%20Maid%20flowchart.drawio.png) show the project plan and game flow.
