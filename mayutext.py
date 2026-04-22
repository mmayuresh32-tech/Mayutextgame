import random

easy_words=["happy", "apple", "tiger","good","small","sad","eating","dance", "jump","train"]
medium_words=["pyhon","planet","money","plant","laptop","improve","build","understand","manage","change"]
hard_words=["analyze","transform","innovate","evolve","efficient","elephant","diamond","mountain","umbrella","computer"]

print("welcome to password guessing game")
print("choose a difficulty level:  easy ,medium or hard")

level =input("enter difficulty:").lower()
if level == "easy" :
    secret = random.choice(easy_words)
elif level == "medium" :
    secret = random.choice(medium_words)
elif level == "hard" :
    secret = random.choice(hard_words)
else:
    print("invalid choice. defaulting to easy level")
    secret = random.choice(easy_words)


attempts = 0
print("\nGuess the secret password")

while True:
    guess = input ("enter your guess: ").lower()
    attempts += 1

    if guess == secret:
        print("congratlaions! you guessed it in {attempts} attempts.")
        break

    hint=""

    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i] :
            hint += guess[i]
        else:
            hint +="__"
            
            
    print("hint: ",hint)
print("game over")