"""
-----------------------------------------------------------------------
ASSIGNMENT 10A: THE RESILIENT PIZZA ENGINE
-----------------------------------------------------------------------
[ ] 1. Header Docstring included.
[ ] 2. Global constant TOPPINGS defined as a Tuple in ALL_CAPS.
[ ] 3. Function 'make_pizza' defines 4 specific parameters.
[ ] 4. 'make_pizza' uses a DEFAULT value for is_delivery.
[ ] 5. main() displays the Global Pantry list to the user.
[ ] 6. main() calls the function using KEYWORD ARGUMENTS.
-----------------------------------------------------------------------
"""

# 🌍 Global Pantry (Tuple)
TOPPINGS = ("pepperoni", "mushrooms", "onions", "sausage", "extra cheese")


# 🍕 Architect Function
def make_pizza(customer, size, topping, is_delivery=False):
    """
    Builds and displays a pizza order.
    """
    print("\n--- ORDER SUMMARY ---")
    print(f"Customer Name: {customer}")
    print(f"Pizza Size: {size}")
    print(f"Topping: {topping}")

    if is_delivery:
        print("Delivery: Yes 🚗")
    else:
        print("Delivery: No (Pickup) 🏃")

    print("Your pizza is being prepared! 🍕\n")


# 🚀 Main Program
def main():
    print("🍕 Welcome to Monty's Pizza Engine!\n")

    # Display Global Pantry
    print("Available Toppings:")
    for item in TOPPINGS:
        print(f"- {item}")

    # User Input
    customer = input("\nEnter your name: ")
    size = input("Choose size (Small/Medium/Large): ").capitalize()
    topping = input("Choose a topping from the list above: ").lower()

    delivery_input = input("Delivery? (yes/no): ").lower()
    is_delivery = True if delivery_input == "yes" else False

    # Function Call using KEYWORD ARGUMENTS
    make_pizza(
        customer=customer,
        size=size,
        topping=topping,
        is_delivery=is_delivery
    )


# ▶️ Run Program
if __name__ == "__main__":
    main()