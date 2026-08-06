def check_password_strength(password):
    has_number = False 
    has_special = False 
    special_chars = "!@#$%^&*()"

    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long."

    for char in password:
        if char.isdigit():
            has_number = True
        elif char in special_chars:
            has_special = True

    if has_number and has_special:
        return "Strong password! ✅"
    else:
        return "Moderate: Try adding numbers and special characters (!@#$%...)."


# Test the function
pwd = input("Enter a password to test: ")
print(check_password_strength(pwd))
