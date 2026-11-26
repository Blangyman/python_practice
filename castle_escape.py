from practice.search import search_castle_room

def show_inventory(items):
    print("You open your bag and find:")
    for item in items:
        print(f"- {item}")

def show_escape_message(attempts):
    print("You unlock the door and slip out into the courtyard.")
    print(f"You escape the castle after trying the door {attempts} times.")

def has_item(items, item_name):
    return item_name in items

inventory = ["Torch", "Bread"]
choice = ""
door_attempts = 0

print("You wake up in a locked room beneath the castle.")

while choice != "quit":
    print()
    print("You can search, check your bag, try the door, or quit.")
    choice = input("What do you do? ").strip().lower()
    
    if choice == "search":
        if has_item(inventory, "Silver Key"):
            print("You search the room again and find nothing else.")
        else:
            search_castle_room(inventory)

    elif choice == "bag":
        show_inventory(inventory)
    
    elif choice == "door":
        door_attempts = door_attempts + 1
        if has_item(inventory, "Silver Key"):
            show_escape_message(door_attempts)
            choice = "quit"
        else:
            print("The door is locked. You need a key to open it.")

    elif choice == "quit":
        print("You decide to stay in the room until you eventually die from thirst.")

    else:
        print("Type 'search', 'bag', 'door', or 'quit' to make a choice.")