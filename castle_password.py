wrong_guesses = 0
answer = ""

while answer != "silver key":
    answer = input("The guard asks, 'What's the password?' ")
    answer = answer.strip().lower()

    if answer != "silver key":
        print("The guard shakes his head. 'Try again.'")
        wrong_guesses = wrong_guesses + 1

print("The guard opens the side door.")
print(f"Wrong guesses: {wrong_guesses}")