from cards import parse_cards
from cards import remaining_deck 
from itertools import combinations
import random 
def count_ranks (cards):  # Counts how many cards of each number
    counts = {}
    for card in cards:
        number =card[0]
        if number in counts:
            counts[number] +=1
        else:
            counts[number] =1

    return counts

def is_flush(cards):         # Determines if cards are in flush
    shapes = []              # Flush: five-card hand where all five cards share the same suit (shape)
    for card in cards:       
        shape = card[1]
        shapes.append(shape)

    return len(set(shapes)) == 1

def is_straight (cards):      # Determines if cards are in straight 
    numbers = []              # Straight: five numbers in a row
    for number in cards:
        value = number[0]
        numbers.append(value)

    numbers.sort()

    if numbers == [2,3,4,5,14]:      #special case: A, 2,3,4,5
        return True
    
    for i in range (4): 
        if numbers[i] +1 != numbers[i+1]:
            return False
        else:
            continue
    return True

def tiebreakOrder (counts): # Card values in order of importance: most repeated first, then highest.
    order = []
    for how_many in [4,3,2,1]:
        group = []
        for number in counts:
            if counts[number]== how_many:
                group.append(number)
        group.sort(reverse = True)
        order.extend(group)
    return order
    

    
    
def evaluate_5(cards):   # Scores exactly 5 cards from 1 (high card) to 10 (royal flush)
    numbers = []         
    for number in cards:
            value = number[0]
            numbers.append(value)
    
    numbers.sort()        

    counts = count_ranks(cards)
    flush = is_flush(cards)
    straight = is_straight(cards)
    order = tiebreakOrder (counts) 
    if numbers == [2,3,4,5,14]:
        order = [5,4,3,2,14]
    pattern = sorted(counts.values(), reverse=True) # Reversed so the first value is always the highest

    if flush and straight and numbers == [10,11,12,13,14]: # Royal Flush
        return (10, order)
    elif flush and straight:  # Straight flush
        return (9, order)
    elif pattern[0] ==4:    # Four of a kind
        return (8, order)
    elif pattern[0] == 3 and pattern[1] == 2:   # Full house
        return (7, order)
    elif flush:             # Flush
        return (6, order) 
    elif straight:          # Straight
        return (5, order)
    elif pattern[0] == 3:   # Three of a kind
        return (4, order)
    elif pattern[0] == 2 and pattern[1]==2:   # Two pair
        return (3, order)
    elif pattern[0] == 2:   # One pair
        return (2, order)
    else:                   # High cards
        return (1, order)

def hand_name(results):    # Turns results from evaluate_5 into a name
    name = {1: "High Cards", 2: "One Pair", 3: "Two Pairs", 4: "Three of a kind", 5: "Straight", 6: "Flush", 
             7: "Full House", 8: "Four of a kind" ,9: "Straight Flush", 10: "Royal Flush"}
    return name[results[0]]

def best_hand (cards):       # Returns best evaluate_5 result from 5–7 cards, by trying every 5-card group
    best = (0,[0])
    for group in combinations(cards, 5):
        score = evaluate_5(group)
        if score[0]>best[0]:
            best = score
        elif score[0] == best[0]:
            if score[1] >best[1]:
                best = score
    return best

def winner(my_cards, opp_cards, board):         # Returns the winner (used in simulations)
    mine = best_hand(my_cards+board)
    theirs = best_hand (opp_cards + board)
    if mine > theirs:
        return "me"
    elif theirs > mine:
        return "opponent"
    else:
        return "tie"


def one_round(my_cards, board):
    cards = remaining_deck (my_cards + board)
    drawing = 7 - len(board)
    possible_cards = random.sample(cards, drawing)
    opp_cards = possible_cards[:2]
    board_cards = possible_cards[2:] + board
    return winner (my_cards, opp_cards, board_cards)

def win_rate (my_cards, board, trials = 10000):  # Monte Carlo simulation(default)
    if trials <= 0 or trials > 10000:
        raise ValueError(f"trials must be between 1 and 10000. You entered {trials}.")
    win = 0
    lose = 0
    tie = 0
    for i in range (trials):
        result = one_round(my_cards, board)
        if result == "me":
            win +=1
        elif result == "opponent":
            lose+=1
        else:
            tie +=1

    return win/trials, tie/trials         # returns win rate and tie rate to help with choosing


    


    
#testing
if __name__ == "__main__":
    hand = parse_cards(["spade k", "heart k", "diamond k", "clover 5", "spade 5"])
    print(count_ranks(hand))   # {13: 3, 5: 2}

    flush = parse_cards(["heart 2", "heart 7", "heart 9", "heart j", "heart a"])
    print(is_flush(flush))   # True
    print(is_flush(hand))    # False

    print(is_straight(parse_cards(["spade 5", "heart 6", "diamond 7", "clover 8", "spade 9"])))   # True
    print(is_straight(parse_cards(["spade 10", "heart j", "diamond q", "clover k", "spade a"])))  # True
    print(is_straight(parse_cards(["spade a", "heart 2", "diamond 3", "clover 4", "spade 5"])))   # True
    print(is_straight(parse_cards(["spade q", "heart k", "diamond a", "clover 2", "spade 3"])))   # False
    print(is_straight(parse_cards(["spade 5", "heart 6", "diamond 9", "clover j", "spade k"])))   # False
    print(is_straight(hand))                                                                       # False

    kk = evaluate_5(parse_cards(["spade k", "heart k", "diamond 9", "clover 7", "spade 5"]))
    qq = evaluate_5(parse_cards(["spade q", "heart q", "diamond a", "clover k", "spade j"]))
    print(kk > qq)       # True

    wheel = evaluate_5(parse_cards(["spade a", "heart 2", "diamond 3", "clover 4", "spade 5"]))
    six   = evaluate_5(parse_cards(["spade 2", "heart 3", "diamond 4", "clover 5", "spade 6"]))
    print(six > wheel)   # True

    seven = parse_cards(["spade a", "heart a", "spade k", "diamond k", "clover k", "spade 2", "heart 7"])
    print(best_hand(seven))    # (7, [13, 14])  full house

    hidden = parse_cards(["spade 2", "heart 5", "diamond 6", "clover 7", "spade 8", "heart 9", "diamond k"])
    print(best_hand(hidden))   # (5, [9, 8, 7, 6, 5])  hidden straight

    my = parse_cards(["spade a", "heart a"])
    print(win_rate(my, []))   # about 0.85