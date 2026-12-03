import random
class Player:
    def __init__(self, health=100, gold=100, atk_bns=0, defense=0):
        self.health = health
        self.gold = gold
        self.atk_bns = atk_bns
        self.defense = defense

class Monster:
    def __init__(self, name, health, min_atk, max_atk, min_gold_drop, max_gold_drop):
        self.name = name
        self.max_health = health
        self.health = health
        self.min_atk = min_atk
        self.max_atk = max_atk
        self.min_gold_drop = min_gold_drop
        self.max_gold_drop = max_gold_drop
    def attack(self, player):
        raw_damage = random.randint(self.min_atk, self.max_atk)
        actual_damage = max(0, raw_damage - player.defense)
        player.health -= actual_damage
        return actual_damage
    def gold_drop(self):
        return random.randint(self.min_gold_drop, self.max_gold_drop)
class Vampire(Monster):
    def attack(self, player):
        actual_damage = super().attack(player)
        heal_amount = actual_damage // 2
        self.health = min(self.max_health, heal_amount + self.health)
        if heal_amount > 0:
            print(f"The Vampire drained your blood and heals for {heal_amount} health")
        return actual_damage
class Goblin(Monster):
    def attack(self, player):
        actual_damage = super().attack(player)
        gold_steal = min(player.gold, actual_damage // 2)
        player.gold -= gold_steal
        print(f"the Goblin stole {gold_steal} gold from you")
        return actual_damage
class Dragon(Monster):
    def attack(self, player):
        if random.randint(1, 3) == 1:
            raw_damage = random.randint(self.min_atk, self.max_atk) + 5
            actual_damage = max(0, raw_damage - (player.defense // 2))
            player.health -= actual_damage
            print(f"the {self.name} unleashed a fire scorch")
            return actual_damage
        else:
            return super().attack(player)
shop_items = {
    "padded": {"cost": 30, "defense": 1, "item_type": "armour"},
    "leather": {"cost": 50, "defense": 2, "item_type": "armour"},
    "chainmail": {"cost": 70, "defense": 3, "item_type": "armour"},
    "splint": {"cost": 130, "defense": 4, "item_type": "armour"},
    "half-plate": {"cost": 160, "defense": 5, "item_type": "armour"},
    "plate": {"cost": 190, "defense": 6, "item_type": "armour"},
    "sword": {"cost": 50, "atk_bns": 1, "item_type": "weapon"},
    "longsword": {"cost": 100, "atk_bns": 2, "item_type": "weapon"},
    "greatsword": {"cost": 150, "atk_bns": 3, "item_type": "weapon"},
    "battleaxe": {"cost": 200, "atk_bns": 4, "item_type": "weapon"},
    "greataxe": {"cost": 250, "atk_bns": 5, "item_type": "weapon"}
}
player = Player()
def shop():
    items_in_shop = random.sample(list(shop_items.keys()), 3)

    while True:
        print(f'\n SHOP, you have {player.gold} gold')
        for item in items_in_shop:
            cost = shop_items[item]["cost"]
            
            item_type = shop_items[item]["item_type"]
            if item_type == "armour":
                defense = shop_items[item]["defense"]
                print(f"- {item}: {cost} gold for {defense} defense")
            elif item_type == "weapon":
                atk_bns = shop_items[item]["atk_bns"]
                print(f"- {item}: {cost} gold for {atk_bns} attack bonus")
        buy = input(f"\nType the item you want to buy or Exit to exit ").lower()
        if buy == "exit":
            print("you left the shop")
            break
        elif buy in items_in_shop:
            cost = shop_items[buy]["cost"]
            if player.gold >= cost:
                player.gold -= cost
                if shop_items[buy]["item_type"] == "armour":
                    player.defense = shop_items[buy]["defense"]
                elif shop_items[buy]["item_type"] == "weapon":
                    player.atk_bns = shop_items[buy]["atk_bns"]
                items_in_shop.remove(buy)
                if shop_items[buy]["item_type"] == "armour":
                    print(f"you equipped {buy}! defense is now {player.defense}")
                elif shop_items[buy]["item_type"] == "weapon":
                    print(f"you equipped {buy}! attack bonus is now {player.atk_bns}")
            else:
                print("you don't have enough gold!")
        else:
            print("that item isn't in the shop right now")
kills = 0
boss_ambush = 15
while player.health > 0:
    if input("do you want to go to the shop? (yes/no) ").lower() == "yes":
        shop()


    if kills == boss_ambush:
        print("a Dragon boss arrives!")
        monster = Dragon("Dragon", 200, 12, 20, 500, 600)
    else:
        monster = random.choice([
            Monster("Normal", 50, 5, 10, 10, 30),
            Monster("Bulk", 100, 5, 10, 20, 60),
            Monster("Heavy", 50, 10, 15, 40, 60),
            Vampire("Vampire", 65, 5, 10, 30, 45),
            Goblin("Goblin", 35, 5, 10, 10, 15)
        ])
        print(f"a {monster.name} appeared! ")
    while player.health > 0 and monster.health > 0:
            choice = ""
            while choice not in ["n", "h"]:
                choice = input("normal attack (n), or heavy attack (h): ").lower()
            if choice == "n":
                damage = random.randint(5,10) + player.atk_bns
                monster.health -= damage
                print(f'You dealt {damage} damage to the {monster.name} monster.')
            elif choice == "h":
                big_hit_chance = random.randint(1,2)
                if big_hit_chance == 2:
                    damage = random.randint(15,20) + (player.atk_bns * 2)
                    monster.health -= damage
                    print(f'you dealt {damage} damage to the {monster.name} monster.')
                elif big_hit_chance == 1:
                    print("You missed!")
            if monster.health <= 0:
                kills += 1
                if isinstance(monster, Dragon) and monster.health <= 0:
                    print("\n you have beat the game!")
                    break
                gold_earned = monster.gold_drop()
                player.gold += gold_earned
                print(f'You defeated the {monster.name} monster and earned {gold_earned} gold! Your total gold: {player.gold}')
                player.health = 100
            else:
                monster_damage = monster.attack(player)
                print(f"The {monster.name} did {monster_damage} damage, you now have {player.health} health.")
    if player.health <= 0:
        print(f'Game over! you have been defeated by {monster.name}')
