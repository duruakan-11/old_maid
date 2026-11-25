# Creating a tuple with the card type and number and removing one queen
numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]

def createDeck():
	deck = []
	
	for number in numbers:
		for suit in suits:
			deck.append((number, suit))
	
	deck.remove(("Q", "Clubs"))

	return deck

