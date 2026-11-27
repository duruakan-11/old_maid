# Simulating the card game Old Maid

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

	player1 = deck[::2]
	player2 = deck[1::2]
	
	return player1, player2

def main():
	deck = createDeck()
	player1, player2 = dealCards(deck)
	
	print("Player 1's hand:", player1)
	print("Player 2's hand:", player2)

if __name__ == "__main__":
	main()