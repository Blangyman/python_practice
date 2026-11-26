answer = input("The guard asks, 'Do you have a pass?' ")
answer = answer.strip().lower()

if answer == "yes":
    print("The guard opens the gate.")
elif answer == "no":
    print("The guard points you towards the town hall to get a pass.")
elif answer == "silver key":
    print("The guard opens a side door.")
else:
    print("The guard frowns. 'I asked for a pass.'")