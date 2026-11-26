import json
from random import randint
from practice.search import search_castle_room
from castle.castle_rules import can_enter_courtyard

def save_game(player, current_location, room_items, gate_open):
    save_data = {
        "player": player,
        "current_location": current_location,
        "room_items": room_items,
        "gate_open": gate_open
    }
    with open("castle_save.json", "w", encoding="utf-8") as save_file:
        json.dump(save_data, save_file, indent=4)
    print("Game saved.")

def load_game():
    try:
        with open("castle_save.json", "r", encoding="utf-8") as save_file:
            return json.load(save_file)
    except FileNotFoundError:
        print("You haven't saved a game yet.")
        return None
    except json.JSONDecodeError:
        print("The save file couldn't be read as JSON.")
        return None

def handle_handaxe_quest(player):
    if player["handaxe_quest"] == "not_started":
        print("The guard says, 'I left my hand axe out in the courtyard, bring it to me and I'll give you 3 coins.'")
        player["handaxe_quest"] = "active"
    elif player["handaxe_quest"] == "completed":
        print("The guard says, 'Thanks again for bringing me my axe.'")
    elif "hand axe" in player["inventory"]:
        player["inventory"].remove("hand axe")
        player["coins"] += 3
        player["handaxe_quest"] = "completed"
        print("You hand over the axe. The guard gives you 3 coins.")
    else:
        print("The guard says, 'Still looking for my hand axe?'")

def talk_to_guard(player):
    replies = {
        "castle": "Most of the garrison left at dawn. It's been quiet since.",
        "gate": "There's a lever in the gatehouse. Pull it and the outer gate will rise.",
    }
    print("The guard looks up. 'What do you want to know?'")
    topic = input(f"Ask about {', '.join(replies)} or quest: ").strip().lower()
    if topic == "quest":
        handle_handaxe_quest(player)
    elif topic in replies:
        print(f'The guard says, "{replies[topic]}"')
    else:
        print("The guard shrugs. 'I can't help you with that.'")

locations = {
    "cell": {
        "description": "You stand in a cold stone cell.",
        "exits": ["corridor"],
    },
    "corridor": {
        "description": "A narrow corridor leads past the cell.",
        "exits": ["cell", "courtyard", "guardroom"],
    },
    "courtyard": {
        "description": "You step into the open air.",
        "exits": ["corridor", "gatehouse"],
    },
    "guardroom": {
        "description": "A guardroom with a table and chairs. A tired guard sits at the table.",
        "exits": ["corridor"],
    },
    "gatehouse": {
        "description": "A heavy lever stands beside the outer gate.",
        "exits": ["courtyard", "road"],
    },
    "road": {
        "description": "You step out onto the road beyond the castle.",
        "exits": ["gatehouse"],
    },
}

current_location = "cell"
player = {
    "health": 7,
    "coins": 5,
    "inventory": ["Torch", "Bread"],
    "handaxe_quest": "not_started",
}
room_items = {
    "guardroom": "rope",
    "courtyard": "hand axe",
}

gate_open = False

while True:
    room = locations[current_location]
    exits = room["exits"]

    print()
    print(room["description"])
    visible_item = room_items.get(current_location)
    if visible_item is not None:
        print(f"You see a {visible_item} here.")
    print(f"Exits: {', '.join(exits)}")

    commands = ["'search'", "'bag'", "'status'", "'rest'", "'quit'", "'save'", "'load'"]
    if visible_item is not None:
        commands.append("'take'")
    if current_location == "gatehouse" and not gate_open:
        commands.append("'pull lever'")
    if current_location == "guardroom":
        commands.append("'talk'")
    command_text = ", ".join(commands[:-1]) + " or " + commands[-1]
    destination = input(f"Choose an exit, or type {command_text}: ").strip().lower()
    
    if destination == "quit":
        break

    elif destination == "search":
        if current_location != "cell":
            print("You find nothing of interest here.")
        elif "Silver Key" in player["inventory"]:
            print("You search the cell again and find nothing else.")
        else:
            search_castle_room(player["inventory"])

    elif destination == "bag":
        print("You open your bag and find:")
        for item in player["inventory"]:
            print(f"- {item}")

    elif destination == "status":
        print(f"Health: {player['health']}")
        print(f"Coins: {player['coins']}")
        if player["handaxe_quest"] == "active":
            print("\nQuests:")
            print("Hand Axe Quest - Bring the guard his hand axe")
        elif player ["handaxe_quest"] == "completed":
            print("\nQuests:")
            print("Hand Axe Quest - Completed")

    elif destination == "rest":
        if player["health"] < 10:
            player["health"] += randint(1, 3)
            player["health"] = min(player["health"], 10)
            print("You rest for a while and regain some health.")
        else:
            print("You are already at full health.")

    elif destination == "take":
        if current_location in room_items:
            found_item = room_items.pop(current_location)
            player["inventory"].append(found_item)
            print(f"You pick up the {found_item}.")
        else:
            print("There's nothing to take here.")

    elif destination == "pull lever":
        if current_location != "gatehouse":
            print("There is no lever here to pull.")
        elif gate_open:
            print("The outer gate is already open.")
        else:
            gate_open = True
            print("You pull the lever, and the outer gate rises.")

    elif destination == "talk":
        if current_location == "guardroom":
            talk_to_guard(player)
        else:
            print("There's nobody here to talk to.")   

    elif destination == "save":
        save_game(player, current_location, room_items, gate_open)

    elif destination == "load":
        saved_game = load_game()

        if saved_game is not None:
            player = saved_game["player"]
            current_location = saved_game["current_location"]
            room_items = saved_game["room_items"]
            gate_open = saved_game["gate_open"]
            print(f"\nGame loaded. You're in the {current_location}.")

    elif destination in exits:
        if destination == "courtyard" and not can_enter_courtyard(player["inventory"]):
            print("The door to the courtyard is locked. You need a key to open it.")
        elif destination == "road" and not gate_open:
            print("The outer gate is closed. There's a lever beside it.")
        else:
            current_location = destination
    
    else:
        print("You can't get there from here.")
