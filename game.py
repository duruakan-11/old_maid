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

def dealCards(deck):
	random.shuffle(deck)

	player1 = deck[::2]
	player2 = deck[1::2]
	
	return player1, player2

if __name__ == "__main__":
    deck = createDeck()
    player1, player2 = dealCards(deck)

    print("Player 1 cards:", len(player1))
    print("Player 2 cards:", len(player2))
    print("Unique cards dealt:", len(set(player1 + player2)))
    print("All cards accounted for:", set(player1 + player2) == set(deck))
