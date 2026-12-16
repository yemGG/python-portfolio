import random


def generate_deck(_suits, _cards):
    random.seed(0)
    n = 0
    deck = [(i, j) for i in _suits for j in _cards]
    random.shuffle(deck)
    while True:
        yield deck[n]
        n += 1
        if n == 52:
            random.shuffle(deck)
            n = 0


suits = ["Spades", "Hearts", "Clubs", "Diamonds"]
cards = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
shuffled_deck = generate_deck(suits, cards)


def get_next_card():
    return next(shuffled_deck)


# DO NOT EDIT ABOVE THIS LINE
# BELOW THIS LINE WILL BE YOUR SOLUTION


while True:
    try:
        sage_money = int(input("Sage’s money: "))
        break
    except:
        print("Sage's money must be an integer.")


while True:
    try:        
        total_games = int(input("Number of games: "))
        break
    except:
        print("Number of games must be an integer")

game_number = 1

def card_point(tuple):

    suit = tuple[0]
    card = tuple[1]

    try:
        card = int(card)
        return card
    
    except:
        if card == "K":
            if suit == "Spades" or suit == "Clubs":
                return 11
            else:
                return 1
        
        else: return 10


while game_number <= total_games:
    print("Game", game_number)
    
    sage_cards = []
    king_cards = []

    sage_total = 0
    king_total = 0

    sage_cards.append(get_next_card())
    sage_cards.append(get_next_card())

    king_cards.append(get_next_card())
    king_cards.append(get_next_card())

    for i in sage_cards:
        sage_total += card_point(i)

    king_total += card_point(king_cards[1])

    print("King's cards: (*){}".format(king_cards[1]))
    print("Total value: {}".format(king_total))

    print("Sage's cards: ", end="")
    for i in sage_cards:
        print(i, end="")
    print("\nTotal value: {}".format(sage_total))

    if sage_total == 21:
        print("It is Blackking! You won!")
        sage_money += 50
        game_number += 1
        continue

    while input("Do you want to hit or stand? [H/S] ") == "H":
        new_card = get_next_card()
        sage_cards.append(new_card)
        sage_total += card_point(new_card)

        print("Sage's cards: ", end="")
        for i in sage_cards:
            print(i, end="")
        print("\nTotal value: {}".format(sage_total))

        if sage_total == 21:
            print("It is Blackking! You won!")
            sage_money += 50
            game_number += 1
            break        

        elif sage_total > 21:
            print("You busted! You lost!")
            sage_money -= 50
            game_number += 1
            break

    if sage_total >= 21: continue

    king_total += card_point(king_cards[0])
    print("King's cards: ", end="")
    for i in king_cards:
        print(i, end="")
    print("\nTotal value: {}".format(king_total))


    while king_total < 17:

        new_card = get_next_card()
        king_cards.append(new_card)
        king_total += card_point(new_card)
        print("King's cards: ", end="")
        for i in king_cards:
            print(i, end="")
        print("\nTotal value: {}".format(king_total))

    if king_total > 21:
        print("King busted! You won!")
        sage_money += 50
        game_number += 1
        continue

    if king_total < sage_total:
        print("You have higher value. You won!")
        sage_money += 50
        game_number += 1
        continue

    elif king_total > sage_total:
        print("King has higher value. You lost!")
        sage_money -= 50
        game_number += 1
        continue

    else:
        print("It is a tie!")
        game_number += 1
        continue

print("Final money is {}".format(sage_money))
