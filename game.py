# Simulating the card game Old Maid

# Creating a tuple with the card type and number and removing one queen
import random

numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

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
