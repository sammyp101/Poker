from cards import parse_cards
from poker import win_rate

def cards_input (question, how_many, taken = []):
    if how_many >7 or how_many <=0:
        raise ValueError (f"Invalid response. You entered {how_many} for number of cards.")
            
    while True:
        try:
            cards = input(question)
            cards = cards.split(",")

            if len(cards)!=how_many: 
                raise ValueError (f"Unexpected amount of cards entered. You entered {len(cards)} instead of {how_many}.")
            cards_list = parse_cards(cards)
            for i in range(len(cards_list)):
                if cards_list[i] in taken:
                    raise ValueError (f"You entered the same card twice: \"{cards[i].strip()}\". Please type again.")
            return cards_list

        except ValueError as error:
            print(error)

         
def printing_rate(my_card, board):
    win, tie = win_rate(my_card, board)
    print(f"Win rate: {win*100 :.1f} %")
    print(f"Tie rate: {tie*100:.1f}%")

def main():
    my_card = cards_input("What are your cards?: " , 2)
    board = []
    printing_rate(my_card, board)

    board= board+ cards_input("What are 3 cards on the board?: " , 3, my_card)
    printing_rate(my_card, board)

    board = board + cards_input("What is 4th card?: ", 1, my_card+board)
    printing_rate(my_card, board)

    board = board + cards_input("What is the last card?: " ,1, my_card+board)
    printing_rate(my_card, board)
    
        

if __name__ == "__main__":
    main()



