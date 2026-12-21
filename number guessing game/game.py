import random
import string


# NUMBER GUESSING GAME

def guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")

    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:

        try:
            guess = int(input("Guess a number between 1 and 100: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Enter a number.")
            continue

        attempts += 1

        if guess == number:

            score = (max_attempts - attempts + 1) * 10

            print("\nCongratulations! You guessed correctly.")
            print("Number of attempts:", attempts)
            print("Your score:", score)

            return

        elif guess < number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")

        print("Remaining attempts:", max_attempts - attempts)

    print("\nGame Over!")
    print("The correct number was:", number)


# WORD COUNTER

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter the text filename: ")

    try:

        with open(filename, "r") as file:
            text = file.read()

        words = text.lower().split()

        clean_words = []

        for word in words:

            word = word.strip(string.punctuation)

            if word:
                clean_words.append(word)

        print("\nTotal number of words:", len(clean_words))

        frequency = {}

        for word in clean_words:

            frequency[word] = frequency.get(word, 0) + 1

        print("\n===== WORD FREQUENCY =====")

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:

        print("File not found! Please check the filename.")

    except PermissionError:

        print("You do not have permission to read this file.")


# MAIN MENU

while True:

    print("\n================================")
    print(" NUMBER GUESSING GAME & WORD COUNTER")
    print("================================")

    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        guessing_game()

    elif choice == "2":

        word_counter()

    elif choice == "3":

        print("Thank you for using the program!")
        break

    else:

        print("Invalid choice! Please try again.")