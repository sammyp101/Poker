# This file is for card collection. It returns the remaining deck by eliminating known cards.
shapes= {"spade" : "s", "clover" : "c", "heart" : "h", "diamond" : "d"}
numbers = {"2" : 2, "3" : 3, "4" : 4, "5" : 5, "6" : 6, "7" : 7, "8" : 8, "9" : 9, "10" : 10, "jack" : 11, "j" : 11, "queen" : 12, "q" : 12, "king" : 13, "k" : 13,  "ace" : 14, "a" : 14}
number_names = {2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9", 10: "10", 11: "Jack", 12: "Queen", 13: "King", 14: "Ace"}

def parse_card (text):
    text = text.lower()
    card_collection = text.split()
    if len(card_collection) !=2:
        raise ValueError (f"Invalid input. You entered {len(card_collection)} words")

    shape,number = card_collection
    if shape not in shapes: 
        raise ValueError (f"Invalid input. Your shape doesn't exist. You entered: {shape}")
    elif number not in numbers:
        raise ValueError (f"Invalid input. Your number is invalid. You entered: {number}")
    return (numbers[number],shapes[shape])

def parse_cards (text_list):
    cards = []
    for text in text_list:
        card = parse_card(text)
        for card2 in cards:
            if card == card2:
                raise ValueError (f"You entered \"{text}\" twice.")
        cards.append(card)
    return cards
                                

def make_deck():
    deck = []
    for shape in shapes.values():
        for number in range (2,15):
            deck.append((number, shape))

    return deck

def remaining_deck(known_cards):          #known_cards == deck from parse_cards
    full_deck = make_deck()
    new_deck = []
    for card in full_deck:
        if card not in known_cards:
            new_deck.append(card)

    return new_deck


#testing 
if __name__ == "__main__":
    print(parse_card("spade a"))
    print(parse_card("Heart 10"))
    print(parse_card("clover j"))
    
    deck = make_deck()
    print(len(deck))   # 52
    print(deck[:3])    # [(2, 's'), (3, 's'), (4, 's')]

    known = [parse_card("spade a"), parse_card("heart k")]
    rest = remaining_deck(known)
    print(len(rest))            # 50
    print((14, 's') in rest)    # False

   

