from castle.castle_rules import can_enter_courtyard

assert not can_enter_courtyard(["Torch", "Bread"])
assert can_enter_courtyard(["Torch", "Bread", "Silver Key"])

print("Courtyard checks passed.")

coins_before = 8
coins_after = 11

assert coins_before == coins_after
