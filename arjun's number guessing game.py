
secret = 27
max_attempts = 5
count = 0
guess = 0

print("=" * 42)
print("NUMBER GUESSING GAME")
print("=" * 42)
print("I have a secret number between 1 and 50.")
print("You have 5 attempts to guess it.")
print("After each wrong guess I will give you a hint.")
print()

# ---------- PART 1: the loop and the guess ----------
while count < max_attempts and guess != secret:
    guess = int(input("Your guess: "))
    count = count + 1

    # ---------- PART 2: win or not ----------
    if guess == secret:
        print()
        print("YAAAAAAAAY Correct! You guessed it in", count, "attempt(s)!")
        print("Well done — you are a number wizard!")
    else:
        if guess > secret:
            diff = guess - secret
        else:
            diff = secret - guess

        if diff >= 20:
            print("BRRRRRRRRRRRRIce cold! You are very far away.")
        elif diff >= 10:
            print("ooooooohhhhhhh  Cold. Still quite a distance to go.")
        elif diff >= 5:
            print("Basically spring now it is Warm! you are defenetly getting closer...")
        else:
            print(" OMG it's litterly almost like lava Hot! lock in!")

        remaining = max_attempts - count
        if remaining > 0:
            print("Lives left: ", end="")
            for i in range(remaining):
                print("heart ", end="")
            print()
            print()

if guess != secret:
    print("=" * 42)
    print("WHOOPS Game over! You used all 5 attempts.")
    print("   The secret number was:", secret)
    print("=" * 42)
    print("great try, you can try it again soon")
