# Agricultural Shop CMD App

products = [
    {"name": "Maize Seeds", "price": 10},
    {"name": "Fertilizer", "price": 25},
    {"name": "Pesticide", "price": 15}
]

cart = []
TAX_RATE = 0.15  # 15%

def show_products():
    print("\n🌾 Available Products:")
    for i, product in enumerate(products):
        print(f"{i+1}. {product['name']} - ${product['price']}")

def add_to_cart():
    show_products()
    choice = int(input("Select product number to buy: "))
    
    if 1 <= choice <= len(products):
        cart.append(products[choice - 1])
        print("✅ Added to cart!")
    else:
        print("❌ Invalid choice")

def view_cart():
    if not cart:
        print("\n🛒 Cart is empty")
        return

    print("\n🛒 Your Cart:")
    total = 0

    for item in cart:
        print(f"- {item['name']} (${item['price']})")
        total += item['price']

    tax = total * TAX_RATE
    final_total = total + tax

    print(f"\nSubtotal: ${total}")
    print(f"Tax (15%): ${tax:.2f}")
    print(f"Total: ${final_total:.2f}")

def main():
    while True:
        print("\n===== 🌱 Agricultural Shop =====")
        print("1. View Products")
        print("2. Buy Product")
        print("3. View Cart")
        print("4. Exit")

        option = input("Choose option: ")

        if option == "1":
            show_products()
        elif option == "2":
            add_to_cart()
        elif option == "3":
            view_cart()
        elif option == "4":
            print("👋 Thank you for using the shop!")
            break
        else:
            print("❌ Invalid option")

# Run the app
main()