Password Generator in Python 3.11

A simple command-line Password Generator built using Python 3.11.
This program generates strong random passwords based on user preferences such as letters, numbers, and symbols.

Features
Generate random passwords
User-defined password length
Option to include:
Letters
Numbers
Symbols
Input validation
Error handling using try-except
Technologies Used
Python 3.11
Built-in Python modules:
random
string
Project Structure
password_generator.py
README.md
How to Run the Program
Step 1: Install Python 3.11

Download Python from:

Python Official Website

Step 2: Save the Code

Save the Python code in a file named:

password_generator.py
Step 3: Open Terminal / Command Prompt

Navigate to the folder where the file is saved.

Example:

cd Desktop
Step 4: Run the Program
python password_generator.py

OR

python3 password_generator.py
Example Output
===== Random Password Generator =====

Enter password length: 10
Include letters? (yes/no): yes
Include numbers? (yes/no): yes
Include symbols? (yes/no): yes

===== Generated Password =====
A@7k#P1z!Q
Input Rules
Password length must be between 4 and 100
At least one character type must be selected
Password length should be numeric only
Error Handling

The program handles:

Invalid number input
Empty character selection
Password length outside allowed range
Modules Explanation
random

Used to randomly select characters for password generation.

string

Provides predefined character sets:

ascii_letters
digits
punctuation
Future Improvements
Copy password to clipboard
Save passwords to a file
Add password strength checker
Create GUI version using Tkinter
Author

Created using Python 3.11.
