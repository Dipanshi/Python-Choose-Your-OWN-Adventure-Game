print("Wecome to the Choose Your Own Adventure game!")
print("You find yourself at a crossroads in a mysterious forest.")
print("Do you want to go left towards the dark cave or right towards the sunny meadow?")
choice1 = input("Type 'left' to go to the cave or 'right' to go to the meadow: ").lower()
if choice1 == "left":
    print("You walk into the dark cave and find a sleeping dragon!")
    choice2 = input("Do you want to 'sneak' past the dragon or 'attack' it? ").lower()
    if choice2 == "sneak":
        print("You successfully sneak past the dragon and find a treasure chest filled with gold! You win!")
    elif choice2 == "attack":
        print("The dragon wakes up and breathes fire! You are burned to a crisp. Game over.")
    else:
        print("Invalid choice. Game over.")
elif choice1 == "right":
    print("You walk into the sunny meadow and find a friendly unicorn!")
    choice2 = input("Do you want to 'befriend' the unicorn or 'ride' it? ").lower()
    if choice2 == "befriend":
        print("The unicorn becomes your loyal companion and you live happily ever after! You win!")
    elif choice2 == "ride":
        print("The unicorn gallops away with you on its back, but you fall off and get lost in the forest. Game over.")
    else:
        print("Invalid choice. Game over.")