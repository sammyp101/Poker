shapes= {"spade" : "s", "clover" : "c", "heart" : "h", "diamond" : "d"}
numbers = {"2" : 2, "3" : 3, "4" : 4, "5" : 5, "6" : 6, "7" : 7, "8" : 8, "9" : 9, "10" : 10, "jack" : 11, "j" : 11, "queen" : 12, "q" : 12, "king" : 13, "k" : 13,  "ace" : 14, "a" : 14}

def parse_card (text):
    text = text.lower()
    parse_card = text.split()
    if len(parse_card) !=2:
        raise ValueError (f"Invalid input. You entered {len(parse_card)} words")

    shape,number = parse_card
    if shape not in shapes: 
        raise ValueError (f"Invalid input. Your shape doesn't exist. You entered: {shape}")
    elif number not in numbers:
        raise ValueError (f"Invalid input. Your number is invalid. You entered: {number}")
    else:
        return (numbers[number],shapes[shape])

if __name__ == "__main__":
    print(parse_card("spade a"))
    print(parse_card("Heart 10"))
    print(parse_card("clover j"))

   

