from cards import parse_cards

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

def evaluate_5(cards):   # Scores exactly 5 cards from 1 (high card) to 10 (royal flush)
    numbers = []         
    for number in cards:
            value = number[0]
            numbers.append(value)
    
    numbers.sort()        

    counts = count_ranks(cards)
    flush = is_flush(cards)
    straight = is_straight(cards)

    pattern = sorted(counts.values(), reverse=True) # Reversed so the first value is always the highest

    if flush and straight and numbers == [10,11,12,13,14]: # Royal Flush
        return 10
    elif flush and straight:  # Straight flush
        return 9
    elif pattern[0] ==4:    # Four of a kind
        return 8
    elif pattern[0] == 3 and pattern[1] == 2:   # Full house
        return 7
    elif flush:             # Flush
        return 6 
    elif straight:          # Straight
        return 5
    elif pattern[0] == 3:   # Three of a kind
        return 4
    elif pattern[0] == 2 and pattern[1]==2:   # Two pair
        return 3
    elif pattern[0] == 2:   # One pair
        return 2
    else:                   # High cards
        return 1
    

                             


    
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

    