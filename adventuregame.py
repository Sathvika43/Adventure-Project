def adventure_game():
    print("Welcome to the Adventure Game!")
    print("You are standing in front of a dark cave.")

    choice1 = input("Enter 'enter' to go inside or 'run' to go back home: ").lower()

    if choice1 == "enter":
        print("You entered the cave and find two tunnels – left and right.")
        choice2 = input("Which tunnel do you choose (left/right)? ").lower()

        if choice2 == "left":
            print("You found a treasure! 🎉 You Win!")
        elif choice2 == "right":
            print("A monster caught you! ❌ You Lose!")
        else:
            print("Invalid choice.")
    elif choice1 == "run":
        print("You chose safety. Game Over.")
    else:
        print("Invalid choice.")

adventure_game()
