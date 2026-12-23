import random
from words import words
from hangman_art import stages
from colorama import Fore, Style, init

init(autoreset=True)

play_again = "Y"

games_played = 0
games_won = 0
games_lost = 0

while play_again == "Y":

    games_played += 1

    print("📊 SCOREBOARD")
    print(f"🎮 Games Played : {games_played}")
    print(f"🏆 Games Won    : {games_won}")
    print(f"💀 Games Lost   : {games_lost}")
    print()

    print(Fore.CYAN + "=" * 40)
    print(Fore.CYAN + "         🎮 HANGMAN GAME 🎮")
    print(Fore.CYAN + "=" * 40)
    print()

    print("🎯 Welcome to Hangman!")
    print()
    print("📝 Enter one letter at a time.")
    print("❤️ You have 6 lives.")
    print("🏆 Guess the word before the Hangman is complete.")
    print()
    print(Fore.GREEN + "🍀 Good Luck!")
    print()

    word = random.choice(words)

    max_lives = 6
    lives = max_lives

    print(f"❤️ Lives : {lives}/{max_lives}")
    print("❤️" * lives)
    print()

    guessed_letters = []
    game_won = False

    while lives > 0:

        print("\n" + "-" * 40)

        print(stages[6 - lives])
        print()

        print("\nWord: ", end="")

        for letter in word:
            if letter in guessed_letters:
                print(letter, end=" ")
            else:
                print("_", end=" ")

        print()

        print("Guessed Letters:", " ".join(guessed_letters))
        print()

        guess = input("Guess a letter: ").upper()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only ONE alphabet letter.")
            continue

        if guess in guessed_letters:
            print(Fore.YELLOW + f"⚠ You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            lives -= 1
            print(Fore.RED + "❌ Wrong Guess!")
            print(f"❤️ Lives : {lives}/{max_lives}")
            print("❤️" * lives)

        for letter in word:
            if letter in guessed_letters:
                print(letter, end=" ")
            else:
                print("_", end=" ")

        print()

        if all(letter in guessed_letters for letter in word):
            print("\n" + "=" * 40)
            print(Fore.GREEN + "🎉 CONGRATULATIONS! 🎉")
            print()
            print(f"You guessed the word: {word}")
            print(f"You finished with {lives} {'life' if lives == 1 else 'lives'} remaining! ❤️")
            print("=" * 40)
            game_won = True
            games_won += 1
            break

    if not game_won:

        games_lost += 1

        print("\n" + "=" * 40)
        print(Fore.RED + "💀 GAME OVER! 💀")
        print()
        print(f"The word was: {word}")
        print("Better luck next time! 🍀")
        print("=" * 40)

    play_again = input("\n🔄 Play Again? (Y/N): ").upper()

print("\n👋 Thanks for playing Hangman!")