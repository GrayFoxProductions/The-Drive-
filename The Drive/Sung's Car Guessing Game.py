sung_audimodel=str.casefold("S4")
guess=""
guess_count=0
guess_limit=3
out_of_guesses= False
name = input("Hello, what is your name?: ")

print("Hello " + name +"." + " My name is HAL 9000. Lets play a guessing game!")

while guess !=sung_audimodel and not(out_of_guesses):
    if guess_count < guess_limit:
        guess=input("Guess Sung's 2018 Audi model: ")
        guess_count += 1

    else:
        out_of_guesses = True

if out_of_guesses:
    print("Sorry, you used your maximum number of guess attempts, Game Over!")

else:
    print("You win " + name + "!" + " You guessed Sung's 2018 Audi model correctly!")

