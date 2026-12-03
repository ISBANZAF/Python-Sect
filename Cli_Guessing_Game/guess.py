import random

def main():
    chances = 2
    level = 1
    number = 10
    score = 0

    print('''
===Welcome to Guessing Game===
Have fun and try your luck guessing the number
        ''')
    
    print(f'''
___Level {level}, Guess the number from 0 to {number}

''')
    guessed = int(input("***input a number and try your luck***"))

    secret = random.randint(0,number)
    while True:

        if guessed == secret:
            chances += 2
            level += 1
            number += number
            score += 50
            secret = random.randint(0, number)
            print(f'''
    Congratulation you guessed the correct number!''')
            cont = input("Next Level? (y/n)")
            while cont.lower() not in ("n", "no", "y", "yes"):
                cont = input("pls enter a valid option")
            if cont.lower() == "n" or cont.lower() == "no":
                break
            if cont.lower() == "y" or cont.lower() == "yes":
                print(f'''
    ___Level {level}, Guess the number from 0 to {number}

''')
                guessed = int(input("***input a number and try your luck***"))
        else:

            if chances == 0:
                print(f'''You ran out of Chances, Your Current level is {level}, and your current score is {score}

''')
                ans = input("Wanna see the answer? (y/n)")
                if ans.lower() == "y" or ans.lower() == "yes":
                    print(f"The correct number is {secret}")
                    return
                else:
                    break
        
            if guessed > secret:
                guessed = int(input(("Your Guess is Greater than the secret number, Try Again! ")))
            elif guessed < secret:
                guessed = int(input(("Your Guess is less than the secret number, Try Again! ")))

            chances -= 1



if __name__ == "__main__":
    main()
