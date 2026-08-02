import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4.")
        return
    
    password=[
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    characters=(string.ascii_letters + string.digits + string.punctuation)
    
    for i in range(length - 4):
        password.append(random.choice(characters))

    random.shuffle(password)
    return"".join(password)
def check_strength(password):
    if len(password) < 8:
        return "Weak"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    if has_upper and has_lower and has_digit and has_symbol:
        return "Strong"
    else:
        return "Medium"

print("=========== PASSWORD GENERATOR ==========")
print("1. Generate Random Password")
print("2. Create Your Own Password")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    length = int(input("Enter password length: "))
    password = generate_password(length)
    print("Generated Password:", password)
    print("Strength:", check_strength(password))

elif choice == "2":
    password = input("Create your own password: ")
    print("Your Password:", password)
    print("Strength:", check_strength(password))

else:
    print("Invalid choice.")
    

user_password=input("\n Enter the generated password again : ")

if user_password==password:
    print("Welcome to our website")
else:
    print("Sorry Enter the correct password")


def save_password (password):
    file = open("passwords.txt", "a")
    file.write(password + "\n")
    file.close()
    print("Password saved successfully!!!!!")
password=input("Enter password to save:")
save_password(password)

def view_passwords():
    try:
        file = open("passwords.txt", "r")
        print("\nSaved Passwords")
        print("----------------")
        print(file.read())
        file.close()
    except:
        print("No saved passwords found.")
view_passwords()
