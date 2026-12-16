
low = 1
high = 10
attempts = 0

print("Think of a number between 1 and 10.")
print("I will try to guess it!")

while low <= high:

    guess = (low + high) // 2
    attempts += 1

    print("My guess is:", guess)
    feedback = input("Higher, Lower or Correct? ").lower().strip()

    if feedback == "higher":
        low = guess + 1

    elif feedback == "lower":
        high = guess - 1

    elif feedback == "correct":
        print("Correct number:", guess)
        print("Total attempts:", attempts)
        break

    else:
        print("Please enter Higher, Lower or Correct.")
        attempts -= 1

else:
    print("No number left. Please check the feedback.")
