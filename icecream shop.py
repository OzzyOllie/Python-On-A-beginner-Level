# Sets price on start to 0kr and makes a list for toppings for future code
price = 0
toppings = ["Chocolate powder", "Tutti Frutti", "Krokan"]

# Prints a warm welcome
print("Hello, welcome to Ole's Ice cream shop where we have the town's best-rated ice creams and customer service!")

# Ask for holder choice
holder = input("First, would you like it in Biscuit or cup?\n").lower()

if holder == "biscuit":
    price += 12
elif holder == "cup":
    price += 7

# Ask for the number of balls
balls = int(input("Okay, so now that you have chosen your holder, how many balls would you like? Oh, the maximum is 4.\n"))

if balls <= 4:
    price += balls * 12
else:
    print("I'm sorry, that's too many balls.")

# Ask for softice topping
topping = input("Would you like softice on top? (Yes/No)\n").lower()

if topping == "yes":
    price += 10

# Display toppings list and ask for additional topping
print(toppings)
topping_2 = input("Would you like any other topping from our toppings list?\n").title()

# Calculate price for each topping
if topping_2 == toppings[0]:
    price += 6
elif topping_2 == toppings[1]:
    price += 8
elif topping_2 == toppings[2]:
    price += 10
else:
    print("What, can you not read the list, or are you fooling me?")

# Ask for strawberry sauce
strawberry = input("Last of all, would you like to have strawberry sauce on that? (Yes/No)\n").lower()

if strawberry == "yes":
    price += 12

# Output the total price
print("Okay, so from all the things you have added to your ice cream, that will be", price, "kr total. Thank you for coming, and please recommend us.")
