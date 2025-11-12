import random
import time

class Card:
    def __init__(self,suit,rank):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank}{self.suit}"

class Player: #class for hand

    def __init__(self):
        self.hand = [] #of type Cards
        self.blackjack = False

    def add_card(self, card):
        self.hand.append(card)

    def total(self):
        total = 0
        count = 0
        for card in self.hand:
            rank = card.rank
            if rank in ('2', '3', '4', '5', '6', '7', '8', '9', '10'):
                total += int(rank)
            elif rank in ('K', 'Q', 'J'):
                total += 10
            else:
                total += 11
                count += 1
        while total > 21 and count > 0:
            total -= 10
            count -= 1
        return total

class Game:
    def __init__(self):
        self.deck = []
        self.dealer = Player()
        self.players = []
        self.num_players = 0

    def shuffle(self):  # shuffle the deck
        for i in range(len(self.deck) - 1, 0, -1):
            j = random.randint(0, i)
            self.deck[i], self.deck[j] = self.deck[j], self.deck[i]

    def deal_card(self):  # deal a card from the deck
        if not self.deck:
            print("deck is empty")
            return
        return self.deck.pop()

    def get_winners(self):
        for i in range(self.num_players):
            time.sleep(0.2)
            player = self.players[i]
            player_total = player.total()
            dealer_total = self.dealer.total()

            if player_total > 21:
                print(f"Player {i + 1} has lost ☹️ (bust)")
            elif dealer_total > 21:
                print(f"Player {i + 1} has won! (higher score than dealer)" if player_total <= 21 else f"Player {i + 1} has lost ☹️ (bust)")
            elif player.blackjack and not self.dealer.blackjack:
                print(f"Player {i + 1} has won with a blackjack!")
            elif self.dealer.blackjack and not player.blackjack:
                print(f"Player {i + 1} has lost ☹️ — dealer has blackjack.")
            elif player_total > dealer_total:
                print(f"Player {i + 1} has won! (higher score than dealer)")
            elif player_total == dealer_total:
                print(f"Player {i + 1} has tied with the dealer")
            else:
                print(f"Player {i + 1} has lost ☹️ (lower score than dealer)")

    def initialise_deck(self):
        self.deck = []
        for i in range (6):
            for suit in ['\u2663' ,'\u2660' ,'\u2665' ,'\u2666']:
                for rank in ['A','2','3','4','5','6','7','8','9','10','J','Q','K']:
                    self.deck.append(Card(suit,rank)) #set up the array for the deck
        self.shuffle()

def main():

    game = Game()
    game.initialise_deck()

    game.num_players = int(input("enter the amount of players: "))  # set up the players
    while game.num_players <= 0 :
        game.num_players = int(input("Invalid number entered. Please re-enter the amount of players: "))
    game.players = []
    continue_flag = True

    for j in range(2):
        game.dealer.add_card(game.deal_card())
    print(f"Dealer shows: {game.dealer.hand[0]} and [hidden card]")
    if game.dealer.total() == 21:
        game.dealer.blackjack = True
        continue_flag = False

    for i in range(game.num_players):
        hand = Player()
        for j in range(2):
            hand.add_card(game.deal_card())
        game.players.append(hand)
        if game.players[i].total() == 21:
            game.players[i].blackjack = True

    for i in range(game.num_players):

        hand = game.players[i]
        cards = ', '.join(f"{card.rank}{card.suit}" for card in hand.hand)
        if game.players[i].blackjack:
            continue_flag = False
            print(f"Player {i + 1} has received a blackjack!")
            if game.dealer.blackjack:
                print(f"Player {i + 1} has tied with the dealer!")
        print(f"Player {i + 1}: {cards} | Total: {hand.total()}")
        time.sleep(0.2)

        if all(player.total() > 21 for player in game.players):
            continue_flag = False

    if continue_flag :
        for i in range (game.num_players):
            time.sleep(0.2)
            while game.players[i].total()<21:
                print (f"Player {i+1}'s turn (Current total is {game.players[i].total()})")
                hit = input(f"player {i+1}, will you stand or hit? ").upper().strip()
                while hit not in ("HIT","STAND"):
                    hit = input ("incorrect text entered. Please re-enter it: ").upper().strip()
                if hit == "STAND":
                    break
                card = game.deal_card()
                game.players[i].add_card(card)
                print(f"Player {i + 1} drew: {card} | Total: {game.players[i].total()}")
                if game.players[i].total() > 21:
                    print("bust!")
                    time.sleep(0.5)

    if continue_flag:
        cards = ', '.join(f"{card.rank}{card.suit}"for card in game.dealer.hand)
        print(f"Dealer reveals hidden card: {game.dealer.hand[1]}")
        print (f"Dealer: {cards} | Total: {game.dealer.total()}")
        while game.dealer.total()<17 :
            if game.dealer.total() > 21:
                print("Dealer has busted!")
                break
            time.sleep(0.2)
            card = game.deal_card()
            game.dealer.add_card(card)
            print(f"Dealer drew: {card} | Dealer stands at: {game.dealer.total()}")
            if game.dealer.total() > 21:
                print("Dealer has busted!")
        time.sleep(0.2)
        game.get_winners()
    else:
        cards = ', '.join(f"{card.rank}{card.suit}" for card in game.dealer.hand)
        print(f"Dealer: {cards} | Total: {game.dealer.total()}")
        game.get_winners()

###main###

while True:
    main()
    flag = input("Do you want to play another round?(y/n) ")
    while flag.upper() not in ('Y','N'):
        flag = input("Invalid input entered. Do you want to play another round?(y/n) ")
    if flag.upper() == 'N':
        print ("thanks for playing!")
        break