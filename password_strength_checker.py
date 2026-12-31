import re
from getpass import getpass

def password_strength_checker(password):


#check if there is digit in the password, has #uppercase, has lowercase, has special character, and #length of password is greater than 15

    if len(password) < 15:
        return "Weak password: Password must be at least 15 characters long."

    if len(password) > 64:
        return "Weak password: Password must not exceed 64 characters."

    if not any(char.isdigit() and not char.isspace() for char in password):
        return "Weak password: Password must contain at least one digit."

    if not any (char.isupper() for char in password):
        return "Weak password: Password must contain at least one uppercase letter."

    if not any (char.islower() for char in password):
        return "Weak password: Password must contain at least one lowercase letter."

    if not re.search(r'[!@#$%^&*(),.?":{}|<>+\-/\[\]]', password):
        return "Medium password: Password must contain at least one special character."
    
    return "Strong password: Password meets all criteria."
    


def main():

   print("Welcome to the Password Strength Checker!")

   while True:
        password = getpass("Enter a password to check its strength (or type 'exit' to quit): ")
    
        if password.lower() == 'exit':
                print("Exiting the Password Strength Checker. Goodbye!")
                break
    
        result = password_strength_checker(password)
        
        print(result)


if __name__ == "__main__":
    main()       