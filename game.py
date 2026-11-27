# Simulating the card game Old Maid

import subprocess
import random

numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

# Creating a tuple with the card type and number and removing one queen
def createDeck():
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
def showHands(playerCards):
	print("Player's hand:")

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

def loopForPairs(playerCards):
	while True:
		showHands(playerCards)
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

def main():
	deck = createDeck()
	player1Cards, player2Cards = dealCards(deck)

	passToPlayer(1)
	loopForPairs(player1Cards)

	passToPlayer(2)
	loopForPairs(player2Cards)

	clearScreen()

if __name__ == "__main__":
	main()