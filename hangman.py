word = "python"
guessed = []

while True:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print(display)

    if display == word:
        print("You Win!")
        break

    guess = input("Enter a letter: ")
    guessed.append(guess)
