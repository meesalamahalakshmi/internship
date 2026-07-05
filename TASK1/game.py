from player import Player
from utils import *
from puzzle import puzzle
from score import get_high_score, save_high_score

def dragon_challenge(player):
    """Dragon battle"""

    print("\n" + "=" * 60)
    print("DRAGON CHALLENGE")
    print("=" * 60)

    print("\nA giant dragon blocks your path!")

    print("\n1. Fight the Dragon")
    print("2. Run Away")

    dragon = input("\nEnter your choice: ")

    if dragon == "1":

        if "Magic Sword" in player.inventory:

            print("\nYou used the Magic Sword!")
            print("After a fierce battle you defeated the Dragon!")

            print("\nThe Dragon injured you.")

            player.lose_life()
            player.add_score(30)

            player.show_status()

            if player.lives == 0:
                game_over()
                return

            treasure_room(player)

        else:

            print("\nYou have no weapon!")

            player.lose_life()

            if player.lives == 0:
                game_over()

    elif dragon == "2":

        print("\nYou escaped.")

        thank_you()

    else:

        invalid_choice()
def treasure_room(player):

    print("\n" + "=" * 60)
    print("TREASURE ROOM")
    print("=" * 60)

    print("\nA Golden Treasure Chest appears.")

    print("\n1. Open Chest")
    print("2. Leave")

    choice = input("\nChoice: ")

    if choice == "1":

        player.add_item("Golden Treasure")

        player.add_score(40)

        player.show_status()

        print("\nFINAL RESULT")

        print("Player :", player.name)
        print("Score :", player.score)
        print("Lives :", player.lives)
        print("\nChecking High Score...")

        if save_high_score(player.score):
            print("New High Score Achieved!")
        else:
            print("High Score Not Beaten.")

        print("Current High Score :", get_high_score())

        print("\nInventory")

        for item in player.inventory:
            print("-", item)

        victory()

    elif choice == "2":

        print("\nYou decided not to open the treasure chest.")
        print("The Lost Temple remains a mystery forever.")
        print("You safely leave the temple.")

        thank_you()

    else:

        invalid_choice()
def golden_door(player):

    print("\nYou opened the Golden Door.")

    print("You found a Magic Sword!")

    player.add_item("Magic Sword")

    player.add_score(20)

    player.show_status()

    dragon_challenge(player)
def wooden_door(player):

    print("\nYou opened the Wooden Door.")

    print("A hidden trap activated!")

    player.lose_life()

    if player.lives == 0:
        game_over()
        return

    player.show_status()

    if puzzle():

        print("\nYou solved the puzzle!")

        player.add_item("Secret Key")

        player.add_score(20)

        player.show_status()

        print("\nYou discover another room...")

        print("There is a Magic Sword inside!")

        player.add_item("Magic Sword")

        player.add_score(10)

        player.show_status()

        dragon_challenge(player)

    else:

        game_over()
def temple(player):

    print("\n1. Golden Door")
    print("2. Wooden Door")

    door = input("\nChoice: ")

    if door == "1":

        golden_door(player)

    elif door == "2":

        wooden_door(player)

    else:

        invalid_choice()
def start_game():

    welcome()

    instructions()

    name = input("\nEnter your name: ")

    player = Player(name)
    print(f"\nWelcome {player.name}!")

    print("Current High Score :", get_high_score())

    player.show_status()

    input("\nPress Enter...")

    print("\n1. Enter Temple")
    print("2. Go Home")

    choice = input("\nChoice: ")

    if choice == "1":

        print("\nYou bravely enter the temple.")

        player.add_score(10)

        temple(player)

    elif choice == "2":

        thank_you()

    else:

        invalid_choice()
def game_over(player):

    if player.lives == 0:
        game_over(player)
        return
