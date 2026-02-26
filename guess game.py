import random
import json

def random_number(start, end):

    return random.randint(start, end)

def difficulty_level():
    while True:
        level = input("Choose difficulty level - Easy (E), Medium (M), Hard (H) : ").upper()
        if level == 'E':
            return 1, 50, 7
        elif level == 'M':
            return 1, 100, 5
        elif level == 'H':
            return 1, 200, 3
        else:
            print("Invalid choice. Please select E, M, or H.")

def load_leaderboard():
    try:
        with open('leaderboard.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_high_scores():
    with open('leaderboard.json', 'w') as f:
        json.dump(leaderboard, f)

def display_leaderboard():
    print("==================================================================")
    print("================== Top 5 High Scores =============================")
    print("==================================================================")

    if not leaderboard:
        print("No scores yet. Be the first!")
        print("==================================================================")

    else:
        for i, (score, name) in enumerate(leaderboard, 1):
            print(f"{i}. {name} : {score} points")
    print("==================================================================")

def user_guess():

    while True:
        try:
            guess = int(input("============= enter your guess: "))
            return guess
        
        except ValueError:
            print("Invalid input. Please enter an integer.")

def attempt_guess(number, chances, multiplier,start,end):

    for attempt in range(1, chances + 1):

        guess = user_guess()
        if guess == number:
            score = (chances - attempt + 1) * multiplier
            print(f"Congratulations! You guessed the number {number} correctly in {attempt} attempts. Your score: {score} points")
            return score
        elif guess < number:
            print("Your guess is too low.")
        elif guess > number:
            print("Your guess is too high.")
        elif guess > end or guess < start :
            print("out of range ! you missed your one of your chances")

        if abs(guess - number) == 1:
            print("\n Woah! You are just 1 away from the number! higher or lower ! come onnnnnnnnn ! \n")
        elif abs(guess - number) <= 2:
            print("\n OMG! Super Close! You're within 2 of the number. its the last shot \n")
        elif abs(guess - number) <= 5:
            print("\n damnnnnnnnnnnnnnnn ! Close! You're within 5 of the number. \n")
        elif abs(guess - number) <= 10:
            print("\n Very close! You're within 10 of the number. \n")
    
    print(f"Sorry, you've used all your chances. The correct number was {number}. Your score: 0 points")
    return 0

def continue_game():

    global leaderboard
    while True:
        start, end, chances = difficulty_level()
        if chances == 7:
            multiplier = 10
        elif chances == 5:
            multiplier = 20
        elif chances == 3:
            multiplier = 30
        print("==================================================================")
        print(f"You have chosen a number between {start} and {end} with {chances} chances to guess.")
        print("==================================================================")
        print("============= Let's begin the game! ==============================")
        print("==================================================================")
        print("============= So now shoot your shot =============================")
        print("==================================================================")
        number = random_number(start, end)
        score = attempt_guess(number, chances, multiplier,start,end)
        old_score = next((entry[0] for entry in leaderboard if entry[1] == username), 0)
        if score > old_score:
            temp_leaderboard = [entry for entry in leaderboard if entry[1] != username]
            if len(temp_leaderboard) < 5 or score > (temp_leaderboard[-1][0] if temp_leaderboard else 0):
                leaderboard = temp_leaderboard + [(score, username)]
                leaderboard.sort(key=lambda x: x[0], reverse=True)
                leaderboard = leaderboard[:5]
                if (score, username) in leaderboard:
                    save_high_scores()
                    print("Congratulations! You made it to the leaderboard!")
                    display_leaderboard()
        play_again = input("Do you want to play again? (y/n): ")
        if play_again.lower() != 'y':
            print("Thank you for playing! Goodbye!")
            break


print("==================================================================")
print("============= Welcome to my guess game ===========================")
print("============= There is three difficulty levels ===================")
print("============= Easy, Medium and Hard ==============================")
print("============= In easy level there is a number between 1 to 50 ====")
print("============= You have 7 chances to guess the number =============")
print("============= In medium level there is a number between 1 to 100 =")
print("============= You have 5 chances to guess the number =============")
print("============= In hard level there is a number between 1 to 200 ===")
print("============= You have 3 chances to guess the number =============")
print("==================================================================")
print("=============        Lucky you       =============================")
print("==================================================================")

username = input("Enter your username: ")

leaderboard = load_leaderboard()

display_leaderboard()

continue_game()

    



