import getpass
import string

def check_password_strength(password):
    score = 0

    # Check minimum length
    if len(password) >= 8:   
        score += 1

    # Check uppercase
    if any(char.isupper() for char in password):
        score += 1

    # Check lowercase
    if any(char.islower() for char in password):
        score += 1

    # Check number
    if any(char.isdigit() for char in password):
        score += 1

    # Check special character
    if any(char in string.punctuation for char in password):
        score += 1

    # Determine strength
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


# Take password input
password = getpass.getpass("Enter your password: ")

# Check strength
strength = check_password_strength(password)

print("\nPassword Strength:", strength)