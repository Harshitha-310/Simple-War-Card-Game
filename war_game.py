import random

class Card:
    """Represents a standard playing card."""
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = self.get_value()

    def __repr__(self):
        return f"{self.rank} of {self.suit}"

    def get_value(self):
        if self.rank in ['J', 'Q', 'K']:
            return {'J': 11, 'Q': 12, 'K': 13}[self.rank]
        elif self.rank == 'A':
            return 14
        else:
            return int(self.rank)


class Standard_deck:
    """Represents a standard deck of 52 cards."""
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    def __init__(self):
        self.cards = [Card(suit, rank) for suit in self.suits for rank in self.ranks]
        self.shuffle()

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, n):
        dealt_cards = self.cards[:n]
        self.cards = self.cards[n:]
        return dealt_cards


# ---- War Game Implementation with Round Limit ----
def play_war(round_limit=1000):
    deck = Standard_deck()
    player1 = deck.deal(26)
    player2 = deck.deal(26)

    round_num = 1
    while player1 and player2 and round_num <= round_limit:
        print(f"\n-- Round {round_num} --")
        card1 = player1.pop(0)
        card2 = player2.pop(0)

        print(f"Player 1 plays: {card1}")
        print(f"Player 2 plays: {card2}")

        if card1.value > card2.value:
            print("Player 1 wins the round!")
            player1.extend([card1, card2])
        elif card2.value > card1.value:
            print("Player 2 wins the round!")
            player2.extend([card2, card1])
        else:
            print("It's a tie! Both cards are discarded.")

        round_num += 1

    # ---- End Conditions ----
    print("\n===== GAME OVER =====")
    if not player1:
        print("Player 2 wins the game!")
    elif not player2:
        print("Player 1 wins the game!")
    else:
        # round limit reached
        print("Round limit reached!")
        if len(player1) > len(player2):
            print("Player 1 wins by having more cards!")
        elif len(player2) > len(player1):
            print("Player 2 wins by having more cards!")
        else:
            print("It's a draw!")


# Run the game
if __name__ == "__main__":
    play_war(round_limit=1000)
