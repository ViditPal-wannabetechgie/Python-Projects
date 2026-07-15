password = input("Generate a password")

if len(password) < 8:
    print("Invalid Password")

elif not any (char.isupper() for char in password):
    print("Invalid Password")

elif not any (char.isdigit() for char in password):
    print("Invalid Password")

else:
    print("Valid Password")