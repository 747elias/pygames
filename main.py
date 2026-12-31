import random

games = ["rock paper scissors" "Number Guessing"]
print("Hi, this is PyGames.")
print("Here you can play different games.")
print("Games:", games)

game = input("What game do you want to play? Enter the number of the game you want to play or 0 to exit the programm: ")

while game != "0":
    if game == "1":
        tie = 0
        won = 0
        lost = 0
        print("Welcome to Rock Paper Scissors!")
        print("Type exit to stop playing.")
        while 1 + 1 == 2:
            usr_i = input("Rock Paper Scissors: ").lower()
            pc_i = random.randint(1, 3)
            if pc_i == 1:
                print("Computer chose Rock")
            elif pc_i == 2:
                print("Computer chose Paper")
            else:
                print("Computer chose Scissors")

            if usr_i == "exit":
                print("Wins:", won)
                print("Losts:", lost)
                print("Ties:", tie)
                break
            elif usr_i == "rock" and pc_i == 1:
                tie += 1
                print("Tie!")
            elif usr_i == "paper" and pc_i == 1:
                won += 1
                print("Won!")
            elif usr_i == "scissors" and pc_i == 1:
                lost += 1
                print("Lost!")
            elif usr_i == "rock" and pc_i == 2:
                lost += 1
                print("Lost!")
            elif usr_i == "paper" and pc_i == 2:
                tie += 1
                print("Tie!")
            elif usr_i == "scissors" and pc_i == 2:
                won += 1
                print("Won!")
            elif usr_i == "rock" and pc_i == 3:
                won += 1
                print("Won!")
            elif usr_i == "paper" and pc_i == 3:
                lost += 1
                print("Lost!")
            elif usr_i == "scissors" and pc_i == 3:
                tie += 1
                print("Tie!")
    elif game == "2":
        print("Welcome to Number Guessing")
        print("The Computer chose an number between 1 and 100. You need to guess the number, after each guess he will say Lower or Higher.")
        gues = []
        while 1 + 1 == 2:
            guesses = 0

            print("New Game")
            pc_i = random.randint(1, 100)
            gewonnen = 0

            while gewonnen == 0:
                usr_i = int(input("Enter your guess (to stop enter 0): "))
                gewonnen = 0
                if usr_i == 0:
                    durchschnitt = sum(gues) / len(gues)
                    print("Average guesses:", durchschnitt)
                    break
                elif usr_i == pc_i:
                    gewonnen = 1
                    guesses += 1
                    gues.append(guesses)
                    print("Correct! you needed", guesses, "guesses!")
                elif usr_i > pc_i:
                    guesses += 1
                    print("Lower")
                elif usr_i < pc_i:
                    guesses += 1
                    print("Higher")
            if usr_i == 0:
                break
