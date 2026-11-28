# Simulating the card game Old Maid

import subprocess
import random

def createTestCards():
	numbers = ["A", "2", "3", "Q"]
	suits = ["Hearts", "Clubs"]
	return (numbers, suits)

def createCards():
	numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
	suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
	return (numbers, suits)


# Creating a tuple with the card type and number and removing one queen
def createDeck():
	numbers, suits = createCards()

	deck = []
	
	for number in numbers:
		for suit in suits:
			deck.append((number, suit))
	
	deck.remove(("Q", "Clubs"))

	return deck

# Shuffling the deck then dealing it between two players
def dealCards(deck):
	random.shuffle(deck)

	player1Cards = deck[::2]
	player2Cards = deck[1::2]
	
	return player1Cards, player2Cards

# Print the player's hand/cards
def showHands(playerCards, playerNumber):
	print(f"Player {playerNumber}'s hand:")

	for number, card in enumerate(playerCards, start=1):
		rank, suit = card
		print(f"{number:2}. {rank} of {suit}")

# Remove a pair of cards from the player's hand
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

def clearScreen():
	subprocess.run(["clear"], check=True)

def passToPlayer(playerNumber):
    clearScreen()
    input(f"Pass the terminal to Player {playerNumber}. Press Enter when ready.")
    clearScreen()

def drawCard(playerCards, opponentCards):
    print("Opponent's cards:")
    for number in range(1, len(opponentCards) + 1):
        print(f"{number:2}. [Face down]")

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