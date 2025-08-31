import random

again = "yes"

while again == "yes":
    genrandom = random.randint(0,100)
    attempt= 0
    guessed = []
    while True:
        try:
            inrandom = int(input("enter a number between 0 and 100:"))
        except ValueError:
            print("Please enter a valid number")
            continue
        if inrandom<0 or inrandom>100:
            print("Please enter a number between 0 and 100")
            continue
        if inrandom in guessed:
            print(f"You guessed {inrandom} ")
            print("Previous guesses were ", guessed)
            continue
        guessed.append(inrandom)
        attempt += 1
        if inrandom == genrandom:
            print("You guessed correctly")
            print("Total attempts:", attempt)
            break
        elif inrandom < genrandom:
            print("You are lower")
            print("Total attempts:", attempt)
        else:
            print("You are higher")
            print("Total attempts:", attempt)
    again = input("Do you want to continue? (yes/no): ")

print("Thank you for playing")