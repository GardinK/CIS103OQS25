import random

def clear_screen():
    print("\n" * 15)

def get_guess_limit(default_limit=15):
    limit = input(f"Enter number of guesses allowed (1–50). Press Enter for default ({default_limit}): ").strip()
    if limit == "":
        return default_limit
    if limit.isdigit():
        n = int(limit)
        if 1 <= n <= 50:
            return n
    print("Invalid number of guesses.\n")
    return get_guess_limit(default_limit)

def get_valid_guess():
    guess = input("Enter a guess (1–150): ")
    if not guess.isdigit():
        print("Invalid guess.\n")
        return None
    guess = int(guess)
    if 1 <= guess <= 150:
        return guess
    print("Invalid guess.\n")
    return None

def play_game(player_name):
    clear_screen()
    number = random.randint(1, 150)
    default_limit = 15
    max_guesses = get_guess_limit(default_limit)
    good = 0
    errors = 0

    while good < max_guesses:
        print(f"Guesses left: {max_guesses - good}")
        print(f"Good guesses made: {good}")
        print(f"Error guesses made: {errors}\n")

        guess = get_valid_guess()

        if guess is None:
            errors += 1
            continue

        good += 1

        if guess == number:
            print("You guessed the number.")
            print(f"The number was: {number}\n")
            break
        elif guess < number:
            print("Your guess is too low.\n")
        else:
            print("Your guess is too high.\n")

    if good == max_guesses and guess != number:
        print("Out of guesses. You lose.")
        print(f"The number was: {number}\n")

    print("Game Summary")
    print("-------------")
    print(f"Result: {'WIN' if guess == number else 'LOSS'}")
    print(f"Good guesses: {good}")
    print(f"Error guesses: {errors}")
    print("-------------\n")

def main():
    name = input("What is your name? ")
    print(f"Hello {name}!\n")
    ans = "y"
    while ans.lower() == "y":
        play_game(name)
        ans = input("Play again? (Y/N): ").strip().lower()
    print("Thanks for playing. Goodbye!")

main()
