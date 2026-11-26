def show_stock(product_prices):
    print("\nThe shop has:")
    for product in product_prices:
        print(f"- {product.title()}: {product_prices[product]} coins")

def ask_quantity():
    while True:
        quantity_text = input("How many would you like to buy? ")
        try:
            quantity = int(quantity_text)
        except ValueError:
            print("Please enter a whole number, like 2.")
            continue
        if quantity <= 0:
            print("Enter a quantity of at least 1.")
            continue
        return quantity

def show_receipt(purchases):
    quantities = {}

    for item in purchases:
        quantities[item] = quantities.get(item, 0) + 1

    print("\nYou leave the shop with:")
    for item in quantities:
        print(f"- {item.title()} x{quantities[item]}")
    print(f"You have {len(purchases)} items in your inventory.")