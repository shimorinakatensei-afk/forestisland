import json
import os
import select
import time
import random


filename = "survival.json"

def loadgame():
    if os.path.exists(filename):
        with open(filename , "r") as f:
            player = json.load(f)
        print(f"Welcome {player['name']}")
        if "last_day_time" not in player:
            player["last_day_time"] = time.time()
    else:
        pname = input("Enter your login: ")
        player = {   
            "name": pname,
            "hp": 100,
            "hunger": 100,
            "day": 0,
            "inventory": ["knife"],
            "last_day_time": time.time()
            }
    return player

def save_player(player):
    with open(filename, "w") as f:
        json.dump(player, f)
    
    input("Press any button to continue...")
    return player

def explore(player):
    print("You are going to the forest.")
    sec = random.randint(1, 5)
    print(f"You will reach your destination for {sec} hours.")
    time.sleep(sec)
    print(f"Done You are finally here. Oops Looks like you're hungry (*-10 Hunger*)")
    player["hunger"] -= 10

    chance = ["Food", "Food", "Food", "Resource", "Resource", "Resource", "wolf", "wolf", "nothing", "nothing"]
    your_chance = random.choice(chance)
    if your_chance == "Food":
        randomfood = random.randint(1, 10)
        if randomfood > 3:
            player["inventory"].append("Apple")
            print("You found an apple!")
        else:
            player["inventory"].append("Meat")
            print("You found Meat!")
    elif your_chance == "Resource":
        randomres = random.randint(1, 2)
        if randomres == 1:
            player["inventory"].append("Stick")
            print("You found a stick!")
        else:
            player["inventory"].append("Stone")
            print("You found a stone!")
    elif your_chance == "wolf":
        print("Oh no this is Wolf! Watch-out!")
        print("Shhhh, SILENCE.")
        time.sleep(3.7)
        print("Oh no he is coming, RUN !")
        if "Sword" in player["inventory"] or "Spear" in player["inventory"]:
            print("You killed him")
            print("Food: + Meat \nHp: - 10")
            player["hp"] -= 10
            player["hunger"] -= 1
            player["inventory"].append("Meat")
        elif "Knife" in player["inventory"]:
            print("You hited him but not killed now be awared!")
            print("HP: - 20")
            player["hp"] -= 20
        else:
            print("Your so lucky and successfully escaped form him but you are really damaged.")
            print("Hp: - 50")
            player["hp"] -= 50
    else:
        print("You Found nothing.")
    return player

def eat(player):
    edible_items = ["Meat", "Apple"]
    has_food = False

    for i, item in enumerate(player["inventory"]):
        if item in edible_items:
            print(f"{item}")
            has_food = True

    if not has_food:
        print("Nothing to eat!")
        return player

    ask = input("Enter what select to eat: ").strip().capitalize()
    if ask in player["inventory"] and ask in edible_items:
        player["inventory"].remove(ask)

        if ask.lower() == "apple":
            print("You ate an apple!")
            player["hunger"] += 10
            player["hp"] += 5
        elif ask.lower() == "meat":
            print("You ate Meat!")
            player["hunger"] += 30
            player["hp"] += 15

        if player["hunger"] > 100:
            player["hunger"] = 100

        if player["hunger"] > 75:
            for i in range(5):
                time.sleep(1) 
                player["hp"] += 5
                print(f"Healing... (+5 HP). Hwalth point now: {player['hp']}")
        if player["hp"] > 100:
            player["hp"] = 100
    else:
        print("You cant eat it or you do no have it.")
    return player

def craft(player):
    recipes = ["Sword", "Spear"]
    
    print("\n========= Crafting Table =========")
    for i, item in enumerate(recipes):
        print(f"{i + 1}. {item}")
        
    ask = input("Choose what you want to craft: ").strip().capitalize()
    
    if ask in recipes:
        
        if ask.lower() == "sword":
            if player["inventory"].count("Stick") >= 1 and player["inventory"].count("Stone") >= 2:
                print("Crafting sword . . .")
                print("Hammering the hot metal...")
                time.sleep(3)
                
                player["inventory"].remove("Stick")
                player["inventory"].remove("Stone")
                player["inventory"].remove("Stone") 
                
                player["inventory"].append("Sword")
                print("Done! You now have a Sword.")
            else:
                print("Not enough Resources! You need: 1 Stick, 2 Stones.")

        elif ask == "Spear":
            if "Stick" in player["inventory"] and "Stone" in player["inventory"]:
                print("Crafting spear . . .")
                print("Sharpening the tip...")
                time.sleep(3)
                
                player["inventory"].remove("Stick")
                player["inventory"].remove("Stone") 
                
                player["inventory"].append("Spear") 
                print("Done! A sharp Spear is now in your inventory.")
            else:
                print("Not enough Resources! You need: 1 Stick, 1 Stone.")
                
    else:
        print("You can't craft that (or check your spelling).")
        
    return player

day_duration = 60
player = loadgame()
while True:
    if player["hp"] <= 0 or player["hunger"] <= 0:
        print("Game Over!")
        if os.path.exists(filename):
            try:
                os.remove(filename)
                print("Save file was deleted you must start a new game next time.")
            except PermissionError:
                print("Could not delete save file")
        break
    else:
        while True:
            current_time = time.time()
            elapsed = current_time - player["last_day_time"]
            if elapsed >= day_duration:
                player["day"] += 1
                player["last_day_time"] = current_time
                player["hunger"] -= 4
                print("New day,  new tasks!")
                save_player(player)
            print("\n" + "="*30)
            print(f"Name:   {player['name']}")
            print(f"Day:    {player['day']} (Next day in {int(day_duration - elapsed)}s)")
            print(f"HP:     {player['hp']}/100")
            print(f"Hunger: {player['hunger']}/100")
            print(f"Bag:    {player['inventory']}")
            print("="*30)
            print("Continue: Press (ANY) button \nQuit: Press(Q/q)")
            ask = input("Enter your choice: ").strip()
            if ask.lower() == "q":
                print("Logging Out. . . .")
                time.sleep(1)   
                exit()
            else:
                while True:
                    print("1. Explore the Forest")
                    print("2. Eat")
                    print("3. Craft")
                    print("4. Save & Exit")
                    select = input("Enter your choice: ")
                    if select == "1":
                        player = explore(player)
                        save_player(player)
                    elif select == "2":
                        player = eat(player)
                        save_player(player)
                    elif select == "3":
                        player = craft(player)
                        save_player(player)
                    elif select == "4":
                        print("Game Saved successfuly, See you next time!")
                        save_player(player)                        
                        exit()
                    else:
                        print("Wrong option.")
                        continue    
                    if player["hp"] <= 0 or player["hunger"] <= 0:
                        print("Game Over!")
                        if os.path.exists(filename):
                            try:
                                os.remove(filename)
                                print("Save file was deleted you must start a new game next time.")
                            except PermissionError:
                                print("Could not delete save file")
                    break