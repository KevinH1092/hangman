import random

list_of_words = ["apple", "banana", "pineapple", "peach", "blueberry",
                 "raspberry", "coconut", "cranberry", "honeyberry", "grapefruit",
                 "guava", "watermelon", "nectarine", "passionfruit",
                 "strawberry", "avocado", "banana", "apricot", "pomegranate"]

# Asks user if they want to play
def ask_user():
    global choice
    choice = input("Welcome to hangman, fruit edition! Would you like to play? (Y for yes, N for no): ")
    if choice == "N":
        print("Alright then, have a good one!")
    elif choice != "Y":
        print('You must enter "Y" or "N".')
        ask_user()
    else:
        print("Your fruit has been generated. It has", len(fruit), "letters.")

# If the user wants to guess the word
def guess():
    guess_choosing = input("Would you like to guess the word? (Y for yes, N for no): ")
    if guess_choosing == "N":
        return "no guess"
    elif guess_choosing != "Y":
        print('You must enter "Y" or "N".')
        return guess()
    else:
        the_guess = input("What is your guess? ")
        return the_guess

def ask_letter():
    letter = input("Enter a letter to guess: ")
    return letter

while True:
    fruit = random.choice(list_of_words)
    winner = False
    letters_incorrect = 0
    guessed = []
    ask_user()
    if choice == "N":
        break

    # Make list for the letters in the word, will use to compare when user inputs letters
    fruit_dict = [letter for letter in fruit]
    # What the user sees, shows the correct letters guessed
    correct_letters = ["_" for i in range(len(fruit))]
    
    while letters_incorrect < 6:
        the_guess = guess()

        # Letting user guess the word
        if fruit == the_guess:
            print("You guessed the word. You won!")
            winner = True
            break
        elif the_guess == "no guess":
            pass
        else:
            letters_incorrect += 1
            print("Incorrect guess.")
            print("You have", (6 - letters_incorrect), "incorrect guesses remaining.")
            if letters_incorrect == 6:
                print("Unfortunately, you have lost. The correct word is", fruit)
            continue

        output = ""
        print("Here's what you have so far:")
        for i in correct_letters:
            output += " " + i

        print(output)

        # Seeing if letter was already guessed
        letter = ask_letter()
        if letter in guessed:
            print("You have already guessed this letter. Guess a different letter.")
            ask_letter()
        else:
            guessed.append(letter)

        if letter in fruit:
            for i in range(len(fruit)):
                if letter == fruit_dict[i]:
                    correct_letters[i] = letter

            print("Correct, the letter is in the word! The word is now updated:")
            output = ""
            for i in correct_letters:
                output += " " + i

            print(output)
    
            
        else:
            letters_incorrect += 1
            print("This letter is not in the word. You have", (6 - letters_incorrect), "incorrect guesses remaining.")
            if letters_incorrect == 6:
                print("Unfortunately you have lost. The correct word is", fruit)


