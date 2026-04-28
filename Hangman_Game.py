import random
def main():

    words = [
        "GRAVITY", "ENERGY", "ELECTRON", "NEUTRON", "PROTON",
        "ALGORITHM", "VARIABLE", "FUNCTION", "COMPILER",
        "GRAVITY", "ENERGY", "ELECTRON", "NEUTRON", "PROTON",
        "ALGORITHM", "VARIABLE", "FUNCTION", "COMPILER"
    ]

    total_size = len(words) # lenght of the list

    randomIndex = random.randint(0, total_size - 1) # index of the words list

    word = words[randomIndex] # Word Choosen

    length = len(word) # Length of the word

    guessed = ['_'] * length # placing '_' for the word and nmber of '_' is length of word

    attempts = 6 # initializing of variable attemps
    correct = 0 # initializing of variable correct

    print("=== HANGMAN GAME STARTED ===")

    while (attempts > 0 and correct < length): # runs till attempt > 0 and correct < length 

        letterExists = False 
        newGuess = False

        print("\nWord : ", end="")
        for i in guessed: # traversal of character in the guessed variable
            print(i, end=" ")

        print(f"\nAttempts Left : {attempts}")

        guess = input("Enter a letter: ") # taking input of character by user

        if len(guess) != 1 or not guess.isalpha(): 
            print("Please enter a single valid letter!")
            continue

        guess = guess.upper() # Changing the character to uppercase

        for i in range(length): 
            if word[i] == guess: # if word[i] is equal to guess character given by the user then
                letterExists = True

                if guessed[i] == '_':
                    guessed[i] = guess # changinf '_' with the guess character
                    correct += 1 # updating the correct variable
                    newGuess = True

        if not letterExists:
            attempts -= 1 # updating the attemps variable
            print("Wrong Guess!")

        elif not newGuess:
            print("Letter already guessed!")

        else:
            print("Correct Guess!")

    if correct == length: # if the correct length is equal to length then
        print(f"\nYou WON! The word was: {word}")
    else:
        print(f"\nYou LOST! The word was: {word}")


# Program Start
if __name__ == "__main__":
    main()
