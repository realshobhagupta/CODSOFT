# CODSOFT Task 3: Rock-Paper-Scissors Game
# A simple command-line game against the computer

import random

def main():
    print("--- Rock, Paper, Scissors Game ---")
    choices = ['rock', 'paper', 'scissors']
    user_score = 0
    computer_score = 0

    while True:
        # Get user input
        user_choice = input("\nEnter your choice (rock/paper/scissors) or type 'quit' to exit: ").lower()
        
        # Check if the user wants to quit
        if user_choice == 'quit':
            print(f"\nFinal Score -> You: {user_score} | Computer: {computer_score}")
            print("Thanks for playing! Goodbye.")
            break
            
        # Validate input
        if user_choice not in choices:
            print("Invalid choice! Please choose rock, paper, or scissors.")
            continue
            
        # Generate computer's choice
        computer_choice = random.choice(choices)
        print(f"Computer chose: {computer_choice}")
        
        # Determine the winner
        if user_choice == computer_choice:
            print("Result: It's a tie!")
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'paper' and computer_choice == 'rock') or \
             (user_choice == 'scissors' and computer_choice == 'paper'):
            print("Result: You win this round! 🎉")
            user_score += 1
        else:
            print("Result: Computer wins this round! 💻")
            computer_score += 1

if __name__ == "__main__":
    main()