# Opakování tříd z cvičení 7 (Complex): základ pro karetní hry -> Prší
#   __init__  -> vytvoření objektu
#   __repr__  -> co vypíše print()
#   __lt__    -> porovnání a < b, díky tomu funguje sorted()
#   __eq__    -> porovnání a == b, díky tomu funguje "in" a list.remove()
#   __len__   -> len(objekt)
#
# Pozor: dvě podtržítka na každé straně!
#
# Prší: 32 mariášových karet, každý hráč dostane 4 karty, jedna karta se otočí na stůl.
# Hraje se karta stejné barvy NEBO stejné hodnoty. Kdo nemůže, lízne si.
# Kdo se první zbaví všech karet, vyhrál.
# (Speciální karty - 7 = lízni 2, eso = stojíš, svršek = změna barvy - doplníme později.)

import random

COLORS = ["srdce", "listy", "kule", "žaludy"]
VALUES = ["7", "8", "9", "10", "spodek", "svršek", "král", "eso"]


# ---------- Karta ----------
class Card:
    def __init__(self, color, value):
        self.color = color                      # string z COLORS, např. "srdce"
        self.value = value                      # string z VALUES, např. "eso"

    def __repr__(self):
        return f"{self.value} {self.color}"     # např. "eso srdce"

    def __eq__(self, other):
        return self.color == other.color and self.value == other.value

    def __lt__(self, other):
        if self.color != other.color:           # nejdřív podle barvy
            return COLORS.index(self.color) < COLORS.index(other.color)
        return VALUES.index(self.value) < VALUES.index(other.value)   # pak podle hodnoty


def createDeck():
    """Return a list of all 32 cards."""
    cards = []
    for color in COLORS:
        for value in VALUES:
            cards.append(Card(color, value))
    return cards


# ---------- Balíček ----------
class Deck:
    def __init__(self):
        self.cards = createDeck()

    def __repr__(self):
        return f"Deck({len(self.cards)} cards)"

    def __len__(self):
        return len(self.cards)

    def shuffle(self):
        random.shuffle(self.cards)

    def isEmpty(self):
        return len(self.cards) == 0

    def draw(self):
        """Take one card from the top of the deck."""
        return self.cards.pop()

    def deal(self, count):
        """Take 'count' cards from the deck and return them as a list."""
        hand = []
        for i in range(count):
            hand.append(self.draw())
        return hand


# ---------- Hráč ----------
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []                          # karty v ruce

    def __repr__(self):
        return f"{self.name}: {sorted(self.hand)}"

    def take(self, cards):
        self.hand.extend(cards)

    def playableCards(self, top):
        """Cards from the hand that can be played on the card 'top'."""
        return [card for card in self.hand if canPlay(card, top)]

    def play(self, card):
        self.hand.remove(card)                  # používá __eq__
        return card

    def hasWon(self):
        return len(self.hand) == 0


# ---------- Pravidla ----------
def canPlay(card, top):
    """In Prší you can play a card of the same color or the same value."""
    return card.color == top.color or card.value == top.value


if __name__ == "__main__":
    print("===== Karta =====")
    a = Card("srdce", "eso")
    b = Card("srdce", "7")
    print(a, b)                                 # volá __repr__
    print("a < b:", a < b)                      # volá a.__lt__(b)
    print("a == Card('srdce', 'eso'):", a == Card("srdce", "eso"))

    print("\n===== Balíček =====")
    deck = Deck()
    print(deck, deck.cards[:5])
    deck.shuffle()
    print("zamícháno:", deck.cards[:5])

    print("\n===== Rozdání =====")
    players = [Player("Anna"), Player("Petr")]
    for player in players:
        player.take(deck.deal(4))
        print(player)
    top = deck.draw()                           # první karta na stůl
    print("na stole:", top, "| v balíčku:", len(deck))

    print("\n===== Jeden tah =====")
    player = players[0]
    options = player.playableCards(top)
    print(player.name, "může zahrát:", options)
    if options:
        top = player.play(options[0])
        print(player.name, "hraje", top)
    else:
        player.take(deck.deal(1))
        print(player.name, "nemůže, lízá si ->", player)
