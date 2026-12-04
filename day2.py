grain = input("Choose and option: 1. 1st Iteration, 2. 2nd Iteration. PLEASE ENTER 1 OR 2: ")

if grain == "1":
    myLunch = input("What did you have for lunch? ")
    print(f"You had {myLunch} for lunch! You need to eat more vegetables and fruits!")
    print(f"It contains more than 100,000 calories, so you need to exercise more!")

elif grain == "2":
    print("Getting to know you")
    first = input("What's your name?: ")
    second = input("What's your favorite food?: ")
    third = input("What's your favourite music?:")
    fouth = input("\033[31mWhere do you live?: \033[0m")
    print(f"Hello {first}, I see that your favorite food is {second}, and you like to listen to {third}. You live in {fouth}.")
else:
    sys.exit("You did not choose a valid option. Please enter 1 or 2.")

