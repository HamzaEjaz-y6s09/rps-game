# I acknowledge the use of ChatGPT (GPT-5, OpenAI, https://chat.openai.com/) to assist in creating this code.
"""
Rock, Paper, Scissors — simple CLI game
Run it with: python rock_paper_scissors.py
"""
import random

choices = ["rock", "paper", "scissors"]

def get_computer_choice():
    return random.choice(choices)

def get_user_choice():
    while True:
        user_input = input("Pick rock, paper, or scissors (r/p/s): ").lower().strip()
        if user_input in ["r", "rock"]:
            return "rock"
        elif user_input in ["p", "paper"]:
            return "paper"
        elif user_input in ["s", "scissors", "scissor"]:
            return "scissors"
        else:
            print("Invalid choice. Try again.")

def decide_winner(user, computer):
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "win"
    else:
        return "lose"

def main():
    print("\nWelcome to Rock, Paper, Scissors!\n")
    user_score = 0
    computer_score = 0
    draws = 0

    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        result = decide_winner(user_choice, computer_choice)

        if result == "win":
            print(f"You chose {user_choice}, computer chose {computer_choice}. You win!")
            user_score += 1
        elif result == "lose":
            print(f"You chose {user_choice}, computer chose {computer_choice}. You lose!")
            computer_score += 1
        else:
            print(f"You both chose {user_choice}. It's a draw!")
            draws += 1

        print(f"Score → You: {user_score} | Computer: {computer_score} | Draws: {draws}\n")

        again = input("Play again? (y/n): ").lower().strip()
        if again not in ["y", "yes"]:
            print("\nThanks for playing! Bye!\n")
            break

if __name__ == "__main__":
    main()
