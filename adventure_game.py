import random
import time
import sys

def print_slow(text, delay=0.03):
    """Prints text slowly for a dramatic effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def start_game():
    print_slow("Welcome to The Mysterious Labyrinth!")
    print_slow("You are a brave adventurer seeking fortune and glory.")
    print_slow("Beware, danger lurks in the shadows...\n")
    
    player = {
        "name": "",
        "hp": 100,
        "max_hp": 100,
        "gold": 0,
        "potions": 2,
        "attack": 15
    }
    
    player["name"] = input("Enter your brave adventurer's name: ")
    print_slow(f"\nWelcome, {player['name']}! Let your journey begin.\n")
    
    game_loop(player)

def game_loop(player):
    while player["hp"] > 0:
        print("\n" + "="*30)
        print(f"HP: {player['hp']}/{player['max_hp']} | Gold: {player['gold']} | Potions: {player['potions']}")
        print("="*30)
        print("What would you like to do?")
        print("1. Explore deeper into the labyrinth")
        print("2. Rest and heal (consume 1 potion)")
        print("3. Flee the labyrinth with your current wealth")
        
        choice = input("> ")
        
        if choice == '1':
            explore(player)
        elif choice == '2':
            heal(player)
        elif choice == '3':
            print_slow(f"You decided to leave the labyrinth safely with {player['gold']} gold.")
            print_slow("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

def explore(player):
    print_slow("You venture deeper into the dark corridors...")
    
    # Random event generation
    events = ["treasure", "enemy", "empty", "trap"]
    # Probabilities: 30% treasure, 40% enemy, 20% empty, 10% trap
    event = random.choices(events, weights=[30, 40, 20, 10], k=1)[0]
    
    if event == "treasure":
        found_gold = random.randint(10, 50)
        player["gold"] += found_gold
        print_slow(f"Lucky! You found a hidden chest containing {found_gold} gold!")
        
    elif event == "empty":
        print_slow("The room is strangely quiet. You find nothing of interest.")
        
    elif event == "trap":
        damage = random.randint(5, 15)
        player["hp"] -= damage
        print_slow(f"Watch out! You stepped on a hidden trap and took {damage} damage!")
        check_death(player)
        
    elif event == "enemy":
        encounter_enemy(player)

def encounter_enemy(player):
    enemies = [
        {"name": "Goblin", "hp": 30, "attack": 8, "gold": 15},
        {"name": "Skeleton", "hp": 45, "attack": 12, "gold": 25},
        {"name": "Orc", "hp": 60, "attack": 18, "gold": 40}
    ]
    
    enemy = random.choice(enemies).copy()
    print_slow(f"\nA wild {enemy['name']} appears!")
    
    while enemy["hp"] > 0 and player["hp"] > 0:
        print(f"\n--- Combat ---")
        print(f"{player['name']}'s HP: {player['hp']} | {enemy['name']}'s HP: {enemy['hp']}")
        print("1. Attack")
        print("2. Run away")
        
        choice = input("> ")
        
        if choice == '1':
            # Player attacks
            player_dmg = random.randint(player["attack"] - 5, player["attack"] + 5)
            enemy["hp"] -= player_dmg
            print_slow(f"You strike the {enemy['name']} for {player_dmg} damage!")
            
            if enemy["hp"] <= 0:
                print_slow(f"You defeated the {enemy['name']}!")
                player["gold"] += enemy["gold"]
                print_slow(f"You looted {enemy['gold']} gold.")
                
                # Chance to drop a potion
                if random.random() < 0.3:
                    player["potions"] += 1
                    print_slow("The enemy dropped a health potion!")
                break
                
            # Enemy attacks
            enemy_dmg = random.randint(enemy["attack"] - 3, enemy["attack"] + 3)
            player["hp"] -= enemy_dmg
            print_slow(f"The {enemy['name']} attacks you for {enemy_dmg} damage!")
            check_death(player)
            
        elif choice == '2':
            # Run away
            if random.random() < 0.5:
                print_slow("You successfully ran away!")
                break
            else:
                print_slow("You failed to escape!")
                # Enemy gets a free attack
                enemy_dmg = random.randint(enemy["attack"] - 3, enemy["attack"] + 3)
                player["hp"] -= enemy_dmg
                print_slow(f"The {enemy['name']} hits you from behind for {enemy_dmg} damage!")
                check_death(player)
        else:
            print("Invalid choice. Please select 1 or 2.")

def heal(player):
    if player["potions"] > 0:
        if player["hp"] == player["max_hp"]:
            print_slow("Your health is already full!")
        else:
            heal_amount = random.randint(20, 40)
            player["hp"] = min(player["max_hp"], player["hp"] + heal_amount)
            player["potions"] -= 1
            print_slow(f"You drink a potion and recover {heal_amount} HP.")
    else:
        print_slow("You don't have any potions left!")

def check_death(player):
    if player["hp"] <= 0:
        print_slow("\n" + "="*30)
        print_slow("You have succumbed to your injuries...")
        print_slow("GAME OVER")
        print_slow(f"Final Gold Collected: {player['gold']}")
        print_slow("="*30)

if __name__ == "__main__":
    try:
        start_game()
    except KeyboardInterrupt:
        print("\nGame exited.")
        sys.exit()
