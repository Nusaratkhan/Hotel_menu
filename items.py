# Define the menu of Restaurant using Dictionary
menu = {
    'Pizza': 40,
    'Pasta': 60,
    'Burger': 90,
    'Salad': 50,
    'Coffee': 80,
}

# Greet
print("🍽️ Welcome to Python Restaurant\n")
print("Menu:")
for item, price in menu.items():
    print(f"{item}: Rs{price}")

order_total = 0

# First Order
item_1 = input("\nEnter the name of the item you want to order: ").title()

# Using membership operator check if present or not
if item_1 in menu:
    order_total += menu[item_1]
    print(f"✅ Your item {item_1} has been added to your order\n") 
else:
    print(f"❌ Sorry! Ordered item '{item_1}' is not available yet.")

# Second Order (Optional)
another_order = input("Do you want to add another item? (Yes/No): ").lower()

if another_order == "yes":
    item_2 = input("Enter the name of the second item you want to order: ").title()
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"✅ Item {item_2} has been added to your order")
    else:
        print(f"❌ Sorry! Ordered item '{item_2}' is not available.")

# Final Bill
print(f"\n💰 The total amount to pay is Rs{order_total}")
