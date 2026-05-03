import random
import time
askoption = 1
cycle = 0
mycards = []
mycardsval = []
mycardssum = 0
dealercards = []
dealercardsval = []
dealercardssum = 0

deck = []
suits = ["Clubs", "Diamonds", "Hearts", "Spades"]
values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
for s in suits:
    for v in values:
        deck.append(v + " of " + s)
print(deck)

def card_value(card):
    if "Ace" in card:
        return 11
    elif "Jack" in card or "Queen" in card or "King" in card:
        return 10
    elif "10" in card:
        return 10
    elif "9" in card:
        return 9
    elif "8" in card:
        return 8
    elif "7" in card:
        return 7
    elif "6" in card:
        return 6
    elif "5" in card:
        return 5
    elif "4" in card:
        return 4
    elif "3" in card:
        return 3
    elif "2" in card:
        return 2

dealercards.append(deck[random.randint(0, len(deck)-1)])
dealercardsval.append(card_value(dealercards[-1]))
dealercardssum += int(dealercardsval[-1])
print()
print("dealer has ", dealercards)
print()
deck.remove(dealercards[-1])


while True:
    if askoption == 0:
        print("type 1 - hit")
        print("type 2 - stay")
        print()
        askoption = int(input("type number: "))
        

    elif askoption == 1:
        mycards.append(deck[random.randint(0, len(deck)-1)])
        mycardsval.append(card_value(mycards[-1]))
        mycardssum += int(mycardsval[-1])
        print("you have", mycards)
        
        
        
        deck.remove(mycards[-1])
        

        if mycardssum > 21:
            for j in range(len(mycards)):
                if mycardsval[j] == 11:
                    mycardsval.pop(j)
                    mycardsval.insert(j, 1)
                    mycardssum -= 10
                    print("ace was converted to 1")
                    break
            if mycardssum > 21:
                print("you busted you loser")       
                break                        
        

        elif mycardssum == 21 and len(mycardsval) == 2:
            print("BLACKJACK")
            break
        print(mycardsval)
        print(mycardssum)
        print()

        cycle += 1
        askoption = 0

    elif askoption == 2:
        

        while True:
            if dealercardssum < 17:
                dealercards.append(deck[random.randint(0, len(deck)-1)])
                dealercardsval.append(card_value(dealercards[-1]))
                dealercardssum += int(dealercardsval[-1])
                print("dealer has ", dealercards)
                print()
                deck.remove(dealercards[-1])
                time.sleep(1.5)

            elif dealercardssum == 21 and len(dealercardsval) == 2:
                print("dealer blackjacked, auto lose")
                break

            elif dealercardssum >= 17 and dealercardssum < 22:
                if dealercardssum > mycardssum:
                    print("dealer wins") 
                elif dealercardssum < mycardssum:
                    print("you win")
                elif dealercardssum == mycardssum:
                    print("its a draw")
                break
            
            elif dealercardssum > 21:
                print("dealer busted you win")
                break

            
        break
 
    else:
        print("you put in an invalid number")