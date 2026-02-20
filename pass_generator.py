import random
import string 

def generate_password(length):
    # Characters to use in password
    letters = string.ascii_letters    # a-zA-Z
    digits = string.digits   # 0-9
    symbols = string.punctuation   # Special characters


    all_characters = letters + digits + symbols


    # Generate password
    password = ''.join(random.choice(all_characters) for _ in range(length))

    return password

#user input
try:
    length = int(input("Enter the desired password length: "))

    if length <= 0:
        print("Please enter a positive number!")
    else:
        password = generate_password(length)
        print("\nGenerated Password:", password)

except ValueError:
    print("Please enter a valid number!")