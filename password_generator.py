# Password Generator in Python 3.11

import random
import string

print("===== Random Password Generator =====")

try:
    # User input for password length
    length = int(input("Enter password length: "))

    # Validate length
    if length < 4 or length > 100:
        print("Password length should be between 4 and 100.")

    else:
        # User choices
        use_letters = input("Include letters? (yes/no): ").lower()
        use_numbers = input("Include numbers? (yes/no): ").lower()
        use_symbols = input("Include symbols? (yes/no): ").lower()

        # Character set
        characters = ""

        if use_letters == "yes":
            characters += string.ascii_letters

        if use_numbers == "yes":
            characters += string.digits

        if use_symbols == "yes":
            characters += string.punctuation

        # Validate character selection
        if characters == "":
            print("You must select at least one character type.")

        else:
            # Generate password
            password = ""

            for i in range(length):
                password += random.choice(characters)

            # Display password
            print("\n===== Generated Password =====")
            print(password)

except ValueError:
    print("Invalid input! Please enter numbers only for password length.")
