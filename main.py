# Simulating the card game Old Maid

import subprocess
import random

# Use createTestCards in this import for a smaller test deck.
from cards import createCards as cardSet


# Build the deck from the selected ranks and suits, then remove the queen of clubs.
def createDeck():
    numbers, suits = cardSet()

    deck = []

    for number in numbers:
        for suit in suits:
            deck.append((number, suit))

    deck.remove(("Q", "Clubs"))

    return deck


# Shuffle the deck and deal alternating cards to the two players.
def dealCards(deck):
	random.shuffle(deck)

	player1Cards = deck[::2]
	player2Cards = deck[1::2]
	
	return player1Cards, player2Cards

# Display the active player's cards with numbered slots.
def showHands(playerCards, playerNumber):
    print(f"Player {playerNumber}'s hand:")
    displayCards(playerCards)

# Read two card numbers, validate the selection, and remove a matching pair.
def removePair(playerCards):
    try:
        first = int(input("Choose the first card number: "))
        second = int(input("Choose the second card number: "))
    except ValueError:
        print("Enter a whole number for each card.")
        return

    if first == second:
        print("Choose two different cards.")
        return

    if not (1 <= first <= len(playerCards) and 1 <= second <= len(playerCards)):
        print("Choose numbers shown in your hand.")
        return

    firstIndex = first - 1
    secondIndex = second - 1

    if playerCards[firstIndex][0] != playerCards[secondIndex][0]:
        print("Those cards have different ranks.")
        return

    # Remove the later card first so the earlier card's index stays the same.
    playerCards.pop(max(firstIndex, secondIndex))
    playerCards.pop(min(firstIndex, secondIndex))
    print("Pair removed!")

# Let the player keep choosing pairs until they decline.
def loopForPairs(playerCards, playerNumber):
	while True:
		showHands(playerCards, playerNumber)
		choice = input("Do you want to remove a pair? (y/n): ").lower()
		
		if choice == 'n':
			return

		if choice == 'y':
			removePair(playerCards)
		else:
			print("Please enter 'y' or 'n'.")

# Clear the terminal so the previous hand is no longer visible on screen.
def clearScreen():
	subprocess.run(["clear"], check=True)

# Hide the previous hand and wait for the next player to press Enter.
def passToPlayer(playerNumber):
    clearScreen()
    input(f"Pass the terminal to Player {playerNumber}. Press Enter when ready.")
    clearScreen()

# Let the active player choose a face-down card from the opponent's hand.
def drawCard(playerCards, opponentCards):
    print("Opponent's cards:")
    displayCards(opponentCards, faceDown=True)

    while True:
        try:
            choice = int(input("Pick a card number: "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if 1 <= choice <= len(opponentCards):
            card = opponentCards.pop(choice - 1)
            playerCards.append(card)
            rank, suit = card
            print(f"You drew {rank} of {suit}.")
            return

        print("Choose one of the numbers shown.")

# Display the five cards in a row with suit symbols and numbered slots.
def displayCards(playerCards, faceDown=False, cardsPerRow=10):
    suitSymbols = {
        "Hearts": "♥",
        "Diamonds": "♦",
        "Clubs": "♣",
        "Spades": "♠",
    }

    if not playerCards:
        print("No cards.")
        return

    for start in range(0, len(playerCards), cardsPerRow):
        row = playerCards[start:start + cardsPerRow]
        cardPictures = []

        for number, (rank, suit) in enumerate(row, start=start + 1):
            if faceDown:
                inside = ["│ ░░░░░ │"] * 5
            else:
                symbol = suitSymbols[suit]
                inside = [
                    f"│ {rank:<5} │",
                    "│       │",
                    f"│ {symbol:^5} │",
                    "│       │",
                    f"│ {rank:>5} │",
                ]

            cardPictures.append([
                "┌───────┐",
                *inside,
                "└───────┘",
                f"{number:^9}",
            ])

        # Print the same line of every card before moving to the next line.
        for line in zip(*cardPictures):
            print("   ".join(line))
        print()

# Deal the cards, run both players' turns, and announce who holds the last queen.
def main():
	deck = createDeck()
	player1Cards, player2Cards = dealCards(deck)

	passToPlayer(1)
	loopForPairs(player1Cards, 1)

	passToPlayer(2)
	loopForPairs(player2Cards, 2)

	hands = [player1Cards, player2Cards]
	currentPlayer = 1

	while len(hands[0]) + len(hands[1]) > 1:
		opponent = 1 - currentPlayer
		playerNumber = currentPlayer + 1
		passToPlayer(playerNumber)

		if hands[opponent]:
			showHands(hands[currentPlayer], playerNumber)
			drawCard(hands[currentPlayer], hands[opponent])
		else:
			print("Your opponent has no cards to draw.")

		loopForPairs(hands[currentPlayer], playerNumber)
		currentPlayer = opponent

	loser = 1 if hands[0] else 2
	print(f"Player {loser} has the last queen and loses!")


if __name__ == "__main__":
	main()