# player.py

class Player:

    def __init__(self, name):
        self.name = name
        self.score = 0
        self.lives = 3
        self.inventory = []

    def add_score(self, points):
        self.score += points

    def lose_life(self):
        self.lives -= 1

    def add_item(self, item):
        self.inventory.append(item)

    def show_status(self):

        print("\n" + "=" * 50)
        print("PLAYER STATUS")
        print("=" * 50)

        print("Player :", self.name)
        print("Score  :", self.score)
        print("Lives  :", self.lives)

        if self.inventory:
            print("Inventory :")
            for item in self.inventory:
                print("-", item)
        else:
            print("Inventory : Empty")

        print("=" * 50)