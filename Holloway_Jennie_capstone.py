def order_food(food):
    choice1 = int(input("Choose 1 for combos or 2 for select individual item"))
    total_cost_food = 0
    individual_options = {
        "Large Popcorn": 10.00, 
        "Medium Popcorn": 8.00, 
        "Small Popcorn": 6.00,
        "Large Drink": 7.00,
        "Medium Drink": 6.00,
        "Small Drink": 5.00,
        "Nachos": 5.50,
        "Hot Dog": 5.50,
        "Candy": 4.25}
    combos = {
        "Combo #1 (1 Large Popcorn, 2 Large Drinks, 1 Candy)": 25.00,
        "Combo #2 (1 Large Popcorn, 2 Large Drinks)": 22.00,
        "Combo #3 (1 Nachos, 1 Medium Drink, 1 Candy)": 15.00,
        "Combo #4 (1 Hot Dog, 1 Medium Drink, 1 Candy)": 15.00,
        "Combo #5 (1 Medium Popcorn, 1 Medium Drink)": 12.00,	
        "Combo #6 (1 Small Popcorn, 1 Small Drink)": 9.00
        }
    food = []
    item_names = list(individual_options.keys())
    item_prices = list(individual_options.values())
    combo_names = list(combos.keys())
    combo_prices = list(combos.values())
    keep_going = True
    while keep_going:
        if choice1 == 1:
            index = 0
            while index < len(combo_names):
                print(f"{index + 1}. {combo_names[index]} - ${combo_prices[index]:.2f}")
                index = index + 1

            pick = int(input("Pick a combo number: "))
            if 1 <= pick <= len(combo_names):
                qty = int(input("How many? "))
                cost = combo_prices[pick - 1] * qty
                total_cost_food = total_cost_food + cost
                food.append(combo_names[pick - 1])
                print(f"Added {qty} x {combo_names[pick - 1]}. Total: ${total_cost_food:.2f}")
            else:
                print("Invalid combo number.")

        elif choice1 == 2:
            index = 0
            while index < len(item_names):
                print(f"{index + 1}. {item_names[index]} - ${item_prices[index]:.2f}")
                index = index + 1

            pick = int(input("Pick an item number: "))
            if 1 <= pick <= len(item_names):
                qty = int(input("How many? "))
                cost = item_prices[pick - 1] * qty
                total_cost_food = total_cost_food + cost
                food.append(item_names[pick - 1])
                print(f"Added {qty} x {item_names[pick - 1]}. Total: ${total_cost_food:.2f}")
            else:
                print("Invalid item number.")

        else:
            print("Invalid choice.")

        again = int(input("Enter 1 for combos, 2 for individual items, or 0 to finish: "))
        if again == 0:
            keep_going = False
        else:
            choice1 = again

    return total_cost_food, food


def total_money(total_cost_food,ticket_toal):
    total_cost = total_cost_food + ticket_toal
    print(f"You will need ${total_cost:.2f} for this visit.")

