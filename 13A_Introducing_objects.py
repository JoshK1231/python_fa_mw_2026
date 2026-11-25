"""
-----------------------------------------------------------------------
ASSIGNMENT 14A: Object practice
-----------------------------------------------------------------------
[ ] 1. Header Docstring included.
[ ] 2. Define a class for a part of your project using PascalCase.
[ ] 3. Use __init__ to set private attributes (__variable).
[ ] 4. Write Setters and Getters for the attributes.
[ ] 5. Write a summary function that returns a formatted description.
[ ] 6. Instantiate two distinct objects and print their summaries.
-----------------------------------------------------------------------
"""
"""
-----------------------------------------------------------------------
Name:Joshua Kline
DATE: [11/24/2026]
FILE: 13A_Introducing_objects.py
-----------------------------------------------------------------------
"""
class Blackjack:

    def __init__(self, hand_type, deck, result):
        self.__hand_type = hand_type
        self.__deck = deck
        self.__result = result

    def get_hand_type(self):
        return self.__hand_type
    def get_deck(self):
        return self.__deck
    def get_result(self):
        return self.__result

    def set_hand_type(self, hand_type):
        self.__hand_type = hand_type
    def set_deck(self, deck):
        self.__deck = deck
    def set_result(self, result):
        self.__result = result

    def get_summary(self):
        return (f"Hand: {self.__hand_type},"
                f"Deck: {self.__deck},"
                f"Result: {self.__result}")
if __name__ == "__main__":
    player = Blackjack("Player", ["6 hearts", "4 clubs"], "10")

    dealer = Blackjack("Dealer", ["Ace spade", "jack diamonds"], "Blackjack")

    print(player.get_summary())
    print("--------------------")
    print(dealer.get_summary())
