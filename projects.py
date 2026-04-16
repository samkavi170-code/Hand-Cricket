import random
def getcomputermove():
    return random.randint(1,10)
def playhandcricket():
    totalscore = 0
    out = False
    
    print("Welcome to Hand Cricket")
    print("Choose a number between 1 and 10 to score runs.")

    while not out:
        usermove = int(input("Your move (1-10): "))
        
        if usermove < 0 or usermove > 10:
            print("Invalid Choose a number between 1 and 10.")
            continue
            
        compmove = getcomputermove()
        print("Computer chose:", compmove)
        
        if usermove == compmove:
            print("OUT The computer matched your number.")
            out = True
            break
        else:
            totalscore = totalscore + usermove
            print("Current Score:", totalscore)
    print("FINAL SCORE:", totalscore, "runs")
playhandcricket()

