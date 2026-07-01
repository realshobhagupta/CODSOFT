# CODSOFT Task 2: Random Password Generator
# This program generates a random password based on user-defined length

import random
import string

def generate_password(length):
    # Define the characters to use in the password (letters, numbers, and symbols)
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate a random password by choosing random characters
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def main():
    print("--- Random Password Generator ---")
    try:
        # Ask the user for the desired password length
        length = int(input("Enter the desired length of the password: "))
        
        if length <= 0:
            print("Please enter a positive number.")
        else:
            # Call the function and print the result
            password = generate_password(length)
            print(f"\nYour Generated Password is: {password}")
            
    except ValueError:
        print("Invalid input! Please enter a valid whole number.")

if __name__ == "__main__":
    main()