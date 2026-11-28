# Return a smaller set of ranks and suits for quick test games.
def createTestCards():
    numbers = ["A", "2", "3", "Q"]
    suits = ["Hearts", "Clubs"]
    return (numbers, suits)

# Return the ranks and suits for a standard 52-card deck.
def createCards():
    numbers = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    return (numbers, suits)
