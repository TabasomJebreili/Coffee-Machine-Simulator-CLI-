MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

water = int(resources["water"])
milk = int(resources["milk"])
coffee = int(resources["coffee"])
money = 0


def price(type_of_coffee):
    price_of_coffee = float(MENU[type_of_coffee]["cost"])
    return price_of_coffee


def report():
    print(f"Water: {water}ml")
    print(f"Milk: {milk}ml")
    print(f"Coffee: {coffee}g")
    print(f"Money: ${money}")


def check(which_coffee):
    if which_coffee == "espresso":
        if water < 50:
            return "water"
        elif coffee < 18:
            return "coffee"
        return True

    elif which_coffee == "latte":
        if water < 200:
            return "water"
        elif coffee < 24:
            return "coffee"
        elif milk < 150:
            return "milk"
        return True

    elif which_coffee == "cappuccino":
        if water < 250:
            return "water"
        elif coffee < 24:
            return "coffee"
        elif milk < 100:
            return "milk"
        return True


def process_coins(q, d, n, p):
    paid = (0.25 * q) + (0.10 * d) + (0.05 * n) + (0.01 * p)
    return paid


go_on = True
while go_on:
    coffee_type = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if coffee_type == "off":
        break

    elif coffee_type == "report":
        report()

    else:
        checking = check(coffee_type)
        if checking:
            print("Please insert coins.")
            quarters = int(input("how many quarters?:"))
            dimes = int(input("how many dimes?:"))
            nickles = int(input("how many nickles?:"))
            pennies = int(input("how many pennies?:"))
            paid_amount = process_coins(quarters, dimes, nickles, pennies)
            price_amount = price(coffee_type)
            if paid_amount >= price_amount:
                change = round((paid_amount - price_amount), 2)
                print(f"Here is ${change} in change.")
                money += price_amount
                print(f"Here is your {coffee_type} ☕️. Enjoy!")
                if coffee_type == "latte":
                    water -= 200
                    milk -= 150
                    coffee -= 24
                elif coffee_type == "espresso":
                    water -= 50
                    coffee -= 18
                elif coffee_type == "cappuccino":
                    water -= 250
                    coffee -= 24
                    milk -= 100

            else:
                print(" Sorry that's not enough money. Money refunded. ")

        else:
            print(f"Sorry there is not enough {checking}.")
