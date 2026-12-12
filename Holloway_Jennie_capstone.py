#Creates a dictionary for 5 movies, then gives formats for each movie, times for each movie, and a range of 50 seats per theatre
movies = {
    "DUNE: 3": { 
        "IMAX" : {
            "1:00 PM": list(range(1, 51)), 
            "4:00 PM": list(range(1, 51)),
            "7:00 PM": list(range(1, 51)), 
            "10:00 PM": list(range(1, 51))
        }, 
        "3D": {
            "4:15 PM": list(range(1, 51)), 
            "8:20 PM": list(range(1, 51))
        }, 
        "STANDARD" : {
            "10:30 AM": list(range(1, 51)), 
            "1:15 PM": list(range(1, 51)), 
            "4:15 PM": list(range(1, 51)),
            "7:00 PM": list(range(1, 51)),
            "11:30 PM": list(range(1, 51))
        }, 
        "RECLINERS" : {
            "3:30 PM": list(range(1, 51)), 
            "4:45 PM": list(range(1, 51)), 
            "5:55 PM": list(range(1, 51)),
            "7:05 PM": list(range(1, 51)),
            "8:45 PM": list(range(1, 51)),
            "10:35 PM": list(range(1, 51))
            }},
    "AVENGERS: DOOMSDAY": { 
        "IMAX" : {
            "10:30 AM": list(range(1, 51)),
            "1:15 PM": list(range(1, 51)),
            "4:15 PM": list(range(1, 51)),
            "7:00 PM": list(range(1, 51)),
            "11:30 PM": list(range(1, 51))
            }, 
        "3D" : {
            "9:15 AM": list(range(1, 51)), 
            "2:20 PM": list(range(1, 51)), 
            "5:55 PM": list(range(1, 51)),
            "11:15 PM": list(range(1, 51)),
            "11:30 PM": list(range(1, 51))
            }, 
        "RECLINERS" : {
            "8:00 AM": list(range(1, 51)),
            "12:10 PM": list(range(1, 51)),
            "4:20 PM": list(range(1, 51)),
            "8:30 PM": list(range(1, 51)),
            "11:55 PM": list(range(1, 51))
            }},
    "ELF": { 
        "STANDARD": {
            "9:15 AM": list(range(1, 51)), 
            "2:45 PM": list(range(1, 51)), 
            "6:05 PM": list(range(1, 51))
            }, 
        "RECLINERS" : {
            "2:15 PM": list(range(1, 51)), 
            "5:30 PM": list(range(1, 51)), 
            "6:00 PM": list(range(1, 51))
            }},
    "THE ODYSSEY": {
        "IMAX" : {
            "3:45 PM": list(range(1, 51)),
            "7:00 PM": list(range(1, 51)),
            "10:00 PM": list(range(1, 51))
            }, 
        "3D": {
            "10:15 AM": list(range(1, 51)),
            "1:35 PM": list(range(1, 51)), 
            "4:45 PM": list(range(1, 51)),
            "7:30 PM": list(range(1, 51)),
            "11:05 PM": list(range(1, 51))
                  }, 
        "RECLINERS" : {
            "9:50 AM": list(range(1, 51)),
            "2:10 PM": list(range(1, 51)), 
            "5:50 PM": list(range(1, 51)),
            "8:25 PM": list(range(1, 51)),
            "11:30 PM": list(range(1, 51))
            }, 
        "STANDARD" : {
            "9:00 AM": list(range(1, 51)), 
            "12:10 PM": list(range(1, 51)), 
            "3:25 PM": list(range(1, 51)),
            "6:40 PM": list(range(1, 51)),
            "10:15 PM": list(range(1, 51))
            }}, 
    "SPIDER MAN: BRAND NEW DAY": {
        "3D" :{
            "2:20 PM": list(range(1, 51)),
            "5:55 PM": list(range(1, 51)),
            "8:35 PM": list(range(1, 51)),
            "11:30 PM": list(range(1, 51))
            }, 
        "RECLINERS" : {
            "10:10 AM": list(range(1, 51)), 
            "1:10 PM": list(range(1, 51)), 
            "4:40 PM": list(range(1, 51)),
            "7:00 PM": list(range(1, 51)),
            "11:10 PM": list(range(1, 51))
            }, 
        "STANDARD" : {
            "8:45 AM": list(range(1, 51)),
            "12:10 PM": list(range(1, 51)),
            "2:55 PM": list(range(1, 51)),
            "6:30 PM": list(range(1, 51)),
            "9:45 PM": list(range(1, 51))
            }}
}
#Creates a dictionary for the prices of each movie format
ticket_prices = {
    "IMAX":20.00,
    "3D": 17.50,
    "RECLINERS": 15.00,
    "STANDARD": 12.50
}
#The choose_movie function is where the user is prompted to select a movie from the 'movies' dictionary.
def choose_movie(movies):
    print("Welcome to the movie theatre. Here are the current movies playing")
    for movie in movies: #displays each movie in the dictionary
        print(movie)
    movie_choice = input("What movie would you like to see?\n").upper()
    while movie_choice not in movies and movie_choice != "EXIT": #checks the user input to see if the movie is in the dictionary or if the user inputs 'EXIT' to quit the program
        movie_choice = input(f"{movie_choice} is not currently being shown. Please choose another movie or enter 'EXIT' ").upper()
    return movie_choice

def choose_format(movie_choice,movies): #The choose_format function prints the formats for the movie_choice that was chosen in the choose_movie function
    print(f"{movie_choice} is currently being shown in: ")
    for format in movies[movie_choice]: #Goes through the 'movies' dictionary and prints the formts the match with movie_choice
        print(format)
    format_choice = input(f"Choose the format you would like to see {movie_choice} in or enter 'EXIT' to go to the previous menu\n").upper()
    while format_choice not in movies[movie_choice] and format_choice != "EXIT": #Checks to see if the input is in the dictionary for formats of movie_choice
        format_choice = input(f"{format_choice} is an invalid format. Please enter a valid format or enter 'EXIT' to go to the previous menu ").upper()
    return format_choice

def choose_time(movie_choice,format_choice, movies): #The choose_time format finds the time in the embedded dictionary for the chosen_movie and prompts the user to choose a time.
    print(f"{movie_choice} is being shown in {format_choice} at:")
    for times in movies[movie_choice][format_choice]:#Goes throuugh the dictionary of formats for chosen_movie to display the times for the each
        print(times)
    time_choice =  input(f"What time would you like to see {movie_choice} in {format_choice} or enter 'EXIT' to return to the main movie menu\n").upper()
    while time_choice not in movies[movie_choice][format_choice] and time_choice != "EXIT":#Makes sure the inputted time is in the dictionary of formats of chosen_movie
        time_choice =  input(f"{time_choice} is an invalid time. Enter a valid time to see {movie_choice} in {format_choice} or enter 'EXIT' to return to the main movie menu ").upper()
    return time_choice

def seat_map(available_seats): #Displays the seat map of a 5 row and 10 collumn theatre
    seat = 1
    for row in range(5):
        for col in range (10):
            if seat in available_seats:
                print(f"{seat:2}",end=" ") #Creates the proper spacing to evenly make the gird of seats
            else:
                print("XX", end=" ") #if seat has already been taken, then the number will be replaced with 'XX' to show that it can not be picked again
            seat +=1
        print()
    return available_seats

def tickets(available_list): #The tickets(availabe_list) function askes the user to choose how many tickets they want then select the seat numbers from the gird made in the seat_map function
    chosen_tickets = int(input("How many tickets would you like to purchase?\n"))
    while chosen_tickets < 1 or chosen_tickets > len(available_list): #Checks to make sure that the user chose a valid number of tickets availiable
       chosen_tickets = int(input(f"Please choose a number of tickets between 1 and {len(available_list)} \n")) 
    selected = [] #creates a list that stores the seat number the user chose
    for ticket in range(chosen_tickets): #Uses a for loop that reapeats for how many tickets the user inputed 
        seat = int(input(f"Select seat {ticket + 1}: "))
        while seat not in available_list or seat in selected: #checks to make sure the ticket is in rang 1-50 and has not been taken already
            seat =int(input("That seat is not available. Please choose another seat: "))
        selected.append(seat) #adds the selected seats to the list of selected seats
    for seat in selected: #Removes the chosen seats from this list so they can not be chosen again
        available_list.remove(seat)
    return selected

def calculate_ticket_cost(selected,format_choice): #The calculate_ticket_cost function adds the ticket prices together with taxes andservice fees 
    price_per_ticket = ticket_prices[format_choice] #Takes the number of tickets times the price per ticket for each format
    service_fee = len(selected) * 2.5 #Adds $2.50 service feee per ticket
    total_ticket_cost_before_tax = (price_per_ticket * len(selected)) + service_fee # Adds the ticket costs and service fees
    tax = (total_ticket_cost_before_tax * .087) #Takes the total cost and multiplies it by 8.7% to account for taxes
    total_cost = total_ticket_cost_before_tax + tax #Adds the total ticket costs with taxes to get a total costs for the tickets
    return total_cost

def movie_order_summary(movie_choice, format_choice, time_choice, selected, total_cost): #The movie_order_summary function prints all of the information gained from the functions above and compiles it into one print menu
    service_fee = len(selected) * 2.5
    print("")
    print("============================================")
    print("               Order Summary                ")
    print("============================================")
    print("")
    print("MOVIE INFORMATION:\n")
    print(f"Movie: {movie_choice}")
    print(f"Format: {format_choice}")
    print(f"Time: {time_choice}")
    print(f"Tickets: {len(selected)}")
    print(f"Seat numbers: {selected}")
    print(f"Service fee: {len(selected)} x $2.50 = ${service_fee:.2f}")
    print(f"Tickets total: ${total_cost:.2f}")
    print("")

def final_menu(): #The final menu function is where the user will be propted to go after they have finished choosing tickets.
    print("what would you like to do next?")
    print("1. Visit the concession stand") #Users can go to the concession stand
    print("2. Buy tickets for another movie")#USers can choose to get tickets for another or the same movie
    print("3. Exit the program")#USers can choose to be done with the program
    final_input = input("Enter option '1', '2', or '3' to proceed: ")
    while final_input not in ["1","2","3"]: #CHecks to make sure the users input is valid
        final_input = input("Enter a valid option. Please enter '1', '2', or '3'")
    return final_input

# This is the concession stand function
def order_food():
    choice1 = int(input("Choose 1 for combos or 2 for select individual item: "))
    total_cost_food = 0
    
    #Regular menu
    individual_options = {
        "Large Popcorn": 10.00, 
        "Medium Popcorn": 8.00, 
        "Small Popcorn": 6.00,
        "Large Drink": 7.00,
        "Medium Drink": 6.00,
        "Small Drink": 5.00,
        "Nachos": 5.50,
        "Hot Dog": 5.50,
        "Candy": 4.25
        }
    
    #Combo menu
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

    #For ordering combos
    while keep_going:
        if choice1 == 1:
            index = 0
            while index < len(combo_names):
                print(f"{index + 1}. {combo_names[index]} - ${combo_prices[index]:.2f}")
                index = index + 1

            pick = int(input("Pick a combo number: "))
            if 1 <= pick <= len(combo_names):
                qty = int(input("How many? "))
                while qty < 1:
                    qty = int(input("Please enter a quantity greater than 0: "))
                cost = combo_prices[pick - 1] * qty
                total_cost_food = total_cost_food + cost
                food.append(combo_names[pick - 1])
                print(f"Added {qty} x {combo_names[pick - 1]}. Total: ${total_cost_food:.2f}")
            else:
                print("Invalid combo number.")

        #For ordering regular menu
        elif choice1 == 2:
            index = 0
            while index < len(item_names):
                print(f"{index + 1}. {item_names[index]} - ${item_prices[index]:.2f}")
                index = index + 1

            pick = int(input("Pick an item number: "))
            if 1 <= pick <= len(item_names):
                qty = int(input("How many? "))
                while qty < 1:
                    qty = int(input("Please enter a quantity greater than 0: "))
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

#Calculates total cost of visit, and sums up order
def total_money(total_cost_food,total_cost,selected,movie_choice,format_choice,food):
    total = total_cost_food + total_cost
    print(f"Your have purchased {selected} tickets to {movie_choice} in {format_choice} format, and {food}. You will need ${total:.2f} for this visit.")

movie_choice = "" #Creates an empty string that allows for the while function below to start
while movie_choice != "EXIT": 
    movie_choice = choose_movie(movies)
    if movie_choice != "EXIT": 
        print(f"\nYou have selected {movie_choice} \n ")
        format_choice = choose_format(movie_choice,movies)
        if format_choice != "EXIT":
            print(f"\nYour current selection is {movie_choice} in {format_choice}\n")
            time_choice = choose_time(movie_choice,format_choice,movies)
            if time_choice != "EXIT":
                print(f"Your current selection is {movie_choice} in {format_choice} at {time_choice}\n")
                available_seats = movies[movie_choice][format_choice][time_choice]
                seat_map(available_seats)
                selected = tickets(available_seats)
                total_cost = calculate_ticket_cost(selected, format_choice)
                movie_order_summary(movie_choice, format_choice, time_choice, selected, total_cost)
                choice = final_menu()
                if choice == "1":
                    total_cost_food,food = order_food()
                    total_money(total_cost_food,total_cost,selected,movie_choice,format_choice,food)
                    choice = input("\nWould you like to purchase more movie tickets? (Y/N): ")
                    if choice.upper() == "N":
                        movie_choice = "EXIT"
                elif choice == "2":
                    print("Returning to main movie menu:")
                elif choice == "3":
                    movie_choice = "EXIT"

print("Thanks for visiting!")



