word = input("Enter a word").lower().strip()

reversed_word = word[::-1]

print(f"DEBUG: Python thinks your word is '{word}'")

if word == reversed_word:
    print("It is Palindrome")
else:
    print("It isn't Palindrome")
