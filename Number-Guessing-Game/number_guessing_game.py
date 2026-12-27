# NUMBER GUESSING GAME 

def game():
    from random import randint
    number_of_attempts = 0
    wins = 0
    guess = randint(1, 10)
    while (number_of_attempts < 3):
        try:
            user = int(input("Guess a number between 1 to 10: "))
            if not (1 <= user <= 10):
                print("Please enter a valid integer between 1 to 10.")
                continue
            elif user == guess:
                print("You guessed it right, The correct answer is ", guess)
                wins += 1
                break
            else:
                print("You guessed it wrong.")
                number_of_attempts += 1
                print(f"\nYou have {3 - (number_of_attempts)} attempts left.")
                if number_of_attempts == 3:
                    print("\nYou have used all your attempts. The correct answer is ", guess)
                    break
        except ValueError:
            print("Please enter a valid integer between 1 to 10.")
            if number_of_attempts == 3:
                print("\nYou have used all your attempts. The correct answer is ", guess)
                break


game()