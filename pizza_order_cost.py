def pizza_order_cost(size, num_toppings, delivery_distance):
   
    if size.lower() == "small":
        base_price = 8
    elif size.lower() == "large":
        base_price = 12
    else:
        raise ValueError("Invalid pizza size. Choose 'small' or 'large'.")

    # Calculate toppings cost
    toppings_cost = num_toppings * 1  # $1 per topping

    # Calculate delivery fee
    if delivery_distance <= 5:
        delivery_fee = 2
    else:
        delivery_fee = 2 + (delivery_distance - 5) * 1

    # Calculate total cost
    total_cost = base_price + toppings_cost + delivery_fee
    return total_cost

print("Welcome to the Python Pizza Order Cost Calculator!")

# Get user input
size = input("Enter pizza size (small/large): ").strip()
try:
    num_toppings = int(input("Enter number of extra toppings: ").strip())
    if num_toppings < 0:
        raise ValueError
except ValueError:
    print("Invalid number of toppings. Setting to 0.")
    num_toppings = 0

try:
    delivery_distance = float(input("Enter delivery distance in miles: ").strip())
    if delivery_distance < 0:
        raise ValueError
except ValueError:
    print("Invalid distance. Setting to 0 (pickup).")
    delivery_distance = 0

# Calculate the total cost
total = pizza_order_cost(size, num_toppings, delivery_distance)

# Display the result
print(f"\nYour total pizza order cost is: ${total:.2f}")
