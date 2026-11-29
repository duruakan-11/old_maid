# Old Maid

A Python card game where players draw and discard matching pairs on a shared terminal to avoid holding the last queen.

## The Problem

I wanted to be able to play Old Maid online. The game needs to hide each player's hand when they pass the terminal to the other player.

## How It Works

`cards.py` provides the card ranks and suits. `main.py` builds and deals the deck, then clears the terminal between players. Each player discards starting pairs by selecting card numbers. Players then alternate drawing from numbered face-down cards and discarding pairs until only the unpaired queen remains.

![System diagram showing deck setup, private handoffs, the turn loop, and the final queen](system-diagram.svg)

## Tech Stack

- **Language:** Python 3
- **Libraries:** `random` for shuffling and `subprocess` for clearing the screen, both from the Python standard library
- **External tools:** Git to clone the repo and a terminal with the `clear` command
- **Data storage:** The deck and hands are lists of `(rank, suit)` tuples held in memory for one game.

## Setup and run

1. Install [Git](https://git-scm.com/install/) and [Python 3](https://www.python.org/downloads/) if needed.
2. Open Terminal on macOS or a Linux terminal. Check your tools with `git --version` and `python3 --version`. No Python packages need to be installed.
3. Clone the repository, enter the project folder, and start the game.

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

### Example Run

After starting the game, press Enter at the handoff prompt. In this sample turn, Player 2 draws card `2` and pairs it with the king already in their hand. The cards you see will vary with the shuffle.

```text
Pick a card number: 2
You drew K of Clubs.
Player 2's hand:
┌───────┐   ┌───────┐
│ K     │   │ K     │
│       │   │       │
│   ♥   │   │   ♣   │
│       │   │       │
│     K │   │     K │
└───────┘   └───────┘
    1           2

Do you want to remove a pair? (y/n): y
Choose the first card number: 1
Choose the second card number: 2
Pair removed!
```

## Roadmap

- [x] Plan the project with an Eisenhower matrix and a game flowchart.
- [x] Build the 51-card deck, shuffle it, and deal to two players.
- [x] Let players select and discard matching pairs by card number.
- [x] Clear the terminal between players to hide their hands.
- [x] Alternate turns and let players draw from numbered face-down cards.
- [x] End the game when one queen remains and announce who loses.
- [x] Add terminal card faces with suit symbols and shaded card backs.
- [x] Document the setup steps and how to play.

## Demo

<!-- Replace the placeholder below with a Markdown link to the video walkthrough. -->
Video walkthrough link pending.

## Project files

- [main.py](main.py) runs the game and handles turns, draws, and discards.
- [cards.py](cards.py) defines the standard and smaller test card sets.
- [Eisenhower matrix](Eisenhower%20Matrix.pdf) and [game flowchart](Old%20Maid%20flowchart.drawio.png) show the project plan and game flow.
