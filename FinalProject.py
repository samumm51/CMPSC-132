import random
def game():
    number=random.randint(1,100)
    found=False
    attempts=0
    allowed_attempts=12
    def validate(x): #determines if the number is a correct input
        if not x.isdigit():
            return False
        return 1 <= int(x) <= 100
    def difficult(): #sets the difficulty
        nonlocal allowed_attempts, attempts, number
        raw = input("Enter 1 for Easy(12 attempts),\n2 for Medium(10 attempts),\n3 for Difficult(7 attempts): ")
        while not raw.isdigit() or int(raw) not in [1, 2, 3]:
            print("Please enter either 1, 2, or 3")
            raw = input("Enter difficulty: ")
        difficulty = int(raw)
        if difficulty == 2:
            allowed_attempts = 10
        elif difficulty == 3:
            allowed_attempts = 7
        else:
            allowed_attempts = 12
    difficult()
    while found==False:
        raw=input("Enter guess:")
        if not validate(raw): #retries if the number is not a correct input
            print("Please enter positive whole number")
        else: #runs if the guess is a correct input
            guess=int(raw)
            if allowed_attempts>attempts: #if the user is not out of attempts
                if guess==number: #if the guess is correct
                    attempts+=1
                    found=True
                    print(f"Correct! \n attempts: {attempts}")
                    print("Press 0 to play again,1 to change difficulty,2 to quit")
                    temp = input()
                    if not temp.isdigit():
                        print("Invalid option, exiting game")
                        return
                    temp = int(temp)
                    if temp==0:
                        game()
                        return
                    elif temp==1:
                        difficult()
                        number = random.randint(1, 100)
                        attempts = 0
                        found = False
                    elif temp==2:
                        print("Thanks for playing!")
                        return
                    else:
                        print("Invalid option, exiting game")
                        return
                elif guess>number: #if the guess is too high
                    attempts+=1
                    print("Too High, guess again")
                else: #if the guess is too low
                    attempts+=1
                    print("Too Low, guess again")
            else: #if the user ran out of attempts
                print(f"Out of attempts, the number was {number}")
                print("Press 0 to play again,1 to change difficulty,2 to quit")
                temp = input()
                if not temp.isdigit():
                    print("Invalid option, exiting game")
                    return
                temp = int(temp)
                if temp==0:
                    game()
                    return
                elif temp==1:
                    difficult()
                    number = random.randint(1, 100)
                    attempts = 0
                    found = False
                elif temp==2:
                    print("Thanks for playing!")
                    return
                else:
                    print("Invalid option, exiting game")
                    return

if __name__ == "__main__": 
    game()
