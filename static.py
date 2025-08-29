import random

easy_word = ["apple","banana","money","job","bat","india"]
medium_word = ["python","jumble","easy","difficult","answer","xylophone"]
hard_word = ["difficult","rainbow","pneumonia","awkward","rhythm","jazz"]

print("Welcome to the word guessing game")
print("Choose a difficulty level: easy, medium, hard")

level = input("Enter difficulty:").lower()
if level == "easy":
    secret = random.choice(easy_word)
elif level == "medium":
    secret = random.choice(medium_word)
elif level == "hard":
    secret = random.choice(hard_word)
else:
    print("Invalid choice. Defaulting to easy level")
    secret = random.choice(easy_word)

attempts =  0
print("\n Guess the secrete password")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1
    
    if guess == secret:
        print(f"Congratulations! You've guessed the word '{secret}' in {attempts} attempts.")
        break
    
    hint = ""
    
    for  i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint +=guess[i]
        else:
            hint += "_"
                
    print(f"Hint: {hint}")
print("Thank you for playing the game!")