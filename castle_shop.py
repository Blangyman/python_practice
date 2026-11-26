from castle.shop_tools import show_stock, ask_quantity, show_receipt

prices = {
    "torch": 3,
    "bread": 2,
    "rope": 5,
}

coins = 5
purchases = []

show_stock(prices)

while True:
    print(f"\nYou have {coins} coins.")
    item_name = input("What would you like to buy? Type 'stock' to see items and prices or 'leave' to go. ").strip().lower()

    if item_name == "stock":
        show_stock(prices)

    elif item_name == "leave":
        break

    elif item_name in prices:
        quantity = ask_quantity()

        cost = prices[item_name] * quantity

        if coins >= cost:
            coins = coins - cost
            for purchase in range(quantity):
                purchases.append(item_name)
            print(f"\nYou bought {quantity} x {item_name.title()}. ")
        else:
            print(f"That costs {cost} coins. You only have {coins}.")
    else:
        print("The shop doesn't sell that.")

show_receipt(purchases)