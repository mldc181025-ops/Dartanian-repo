import random
player = {
    "health": 100, 
    "defense": 0,
    "gold": 100,
}
normal_monster = {
    "name": "Normal",
    "health": 50,
    "attack": random.randint(5,10),
    "gold_drop": random.randint(30,50)
}
bulk_monster = {
    "name": "Bulk",
    "health": 100,
    "attack": random.randint(5,10),
    "gold_drop": random.randint(50,100)
}
heavy_monster = {
    "name": "Heavy",
    "health": 50,
    "attack": random.randint(10,15),
    "gold_drop": random.randint(75,90)
}
shop_items = {
    "padded": {"cost": 30, "defense": 1},
    "leather": {"cost": 50, "defense": 2},
    "chainmail": {"cost": 70, "defense": 3},
    "splint": {"cost": 130, "defense": 4},
    "half-plate": {"cost": 160, "defense": 5},
    "plate": {"cost": 190, "defense": 6}
}
def shop():
    items_in_shop = random.sample(list(shop_items.keys()), 3)

    while True:
        print(f'\n SHOP, you have {player["gold"]} gold')
        for item in items_in_shop:
            cost = shop_items[item]["cost"]
            defense = shop_items[item]["defense"]
            print(f"- {item}: {cost} gold for {defense} defense")
        buy = input("\nType the armour you want to buy or Exit to exit ").lower()
        if buy == "exit":
            print("you left the shop")
            break
        elif buy in items_in_shop:
            cost = shop_items[buy]["cost"]
            if player["gold"] >= cost:
                player["gold"] -= cost
                player["defense"] = shop_items[buy]["defense"]
                items_in_shop.remove(buy)
                print(f"you equipped {buy}! defense is now {player['defense']}")
            else:
                print("you don't have enough gold!")
        else:
            print("that item isn't in the shop right now")
while player["health"] > 0:
    enter_shop = input("do you want to go to the shop? (yes/no) ").lower()
    if enter_shop == "yes":
        shop()
        monster = random.choice([normal_monster, bulk_monster, heavy_monster]).copy()
        print(f"a {monster['name']} appeared! ")
        while player["health"] > 0 and monster["health"] > 0:
            
            choice = input("normal attack (n), or heavy attack (h): ")
            if choice == "n":
                damage = random.randint(5,10)
                monster["health"] -= damage
                print(f'You dealt {damage} damage to the {monster["name"]} monster.')
            elif choice == "h":
                big_hit_chance = random.randint(1,2)
                if big_hit_chance == 2:
                    damage = random.randint(15,20)
                    monster["health"] -= damage
                    print(f'you dealt {damage} damage to the {monster["name"]} monster.')
                elif big_hit_chance == 1:
                    print("You missed!")
            if monster["health"] <= 0:
                print(f'You got {monster["gold_drop"]} gold')
                player["gold"] += monster["gold_drop"]
                player["health"] = 100
            else:
                monster_damage = max(0, monster["attack"] - player["defense"])
                player["health"] -= monster_damage
                print(f'The {monster["name"]} monster dealt {monster_damage} damage! Your health: {player["health"]}')

            print(f"Game over! you have been defeated by {monster["name"]}")