from validator_collection import validators


try:
    email = str(input("What's your email address? ").strip().lower())
    email = validators.email(email, allow_empty = True)
    print("Valid")
except ValueError:
    print("Invalid")
