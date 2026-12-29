from operator import add


def place_order(inv):
    username = get_username()

    while True:
        # User selects product
        order_num = select_product(inv, username)
        if order_num == None:
            print("returning to main menu")
            return None # (Work on this) Parent function receives None in place of two values.

        # User selects quantity
        selection = select_quantity(inv, order_num)
        if selection == None:
            continue    # Return to start of loop if user exits func
        sel_prod, user_prod, user_units = selection # Unpacks returned variable because following funcs need those values

        # User confirms order
        user_order = confirm_order(sel_prod, user_prod, user_units, username)
        if user_order == None:
            continue    # Return to start of loop is user exits func
        return user_order, username



def manage_stock(action_num, quantity, product):
    # Action 1 equals add, action 2 equals subtract
    if action_num == 1: # The adding statement
        product["stock"] = product["stock"] + quantity
        return

    if action_num == 2: # The subtraction statement
        product["stock"] = product["stock"] - quantity
        return

def confirm_order(sel_prod, user_prod, user_units, username):
    print(f"""\nYou chose the {user_prod['model']}.
\nStorage: {user_prod['storage']}
Price: ${user_prod['price']}
Units: {user_units}
Final Price: ${user_prod['price'] * user_units}
""")

    if user_prod['stock'] < 100:
            print(f"Hurry, only {user_prod['stock']} left in stock!")

    while True:# STOCK UPDATE LOOP
        order_yn = input("Would you like to order this item? (y/n): ")
        if order_yn == "y":
            # Checking stock via function
            manage_stock(2, user_units, sel_prod)
            print(f"\nOrder for {user_prod["model"]} placed. Thank you {username}!")
            user_order = (username, user_prod, user_units, ({user_prod['price'] * user_units}))
            return user_order

        if order_yn == "n":
            return None

        else:
            print("Please enter either y or n\n")
            continue


def select_product(inv, username):
    print(f"\nWelcome {username}! Here is the selection of products here at Apple:")
    print("\n")
    show_inventory(inv)

    while True:# PRODUCT SELECTION LOOP
        order_num_input = input('\nWhich product would you like to order? (Input the product number) (e to exit):  ')

        if order_num_input == ("e"):    # Exiting "place_order" func
            return None

        # User input error checking
        try:
            order_num = int(order_num_input)
        except ValueError:
            print("\nPlease select a product number or 'e' to exit.")
            continue

        # Exception Handling
        if order_num in inv:
            print("\nProduct found.")
            return order_num
        else:
            print("\nPlease input a number from the list of products.")
            continue

def select_quantity(inventory, order_num):
    sel_prod = inventory[order_num]
    user_prod = sel_prod.copy()

    while True:
        user_units_input = input(f"\nHow many units would you like to buy? There are {user_prod["stock"]} units in stock. (Enter a number, e to exit): ")
        if user_units_input == "e":
            return None

        try:
            user_units = int(user_units_input)
        except ValueError:
            print("Please select a number (or e to exit).")
            continue

        if user_units > user_prod["stock"]:
            print("\nYou have ordered above the current quantity. Please order within the available quantity.")
            continue
        if user_units <= 0:
            print("\nQuantities cannot be equal to or less than 0. Please order within the available quantity.")
            continue


        return sel_prod, user_prod, user_units

def get_username():
    username = input("What's your name? ")
    return username

def show_inventory(inv):
    for prod_id, prod_specs in inv.items():
        print(f"\n {prod_id}. {prod_specs["model"]} --- Storage: {prod_specs["storage"]} --- Price: ${prod_specs["price"]} --- Units left: {prod_specs["stock"]}\n")


def main():
    # Dictionary of models in inventory.
    inventory = {
        1: {'model': "Iphone 15 Pro Max", 'storage': "512GB", "price": 600, "stock": 550},
        2: {'model': "Iphone 16", "storage" : "128GB", "price": 700, "stock": 260},
        3: {'model': "Iphone 16 Pro", "storage" : "256GB", "price": 900, "stock": 400},
        4: {'model': "Iphone 17 Pro Max", "storage": "512GB", "price": 1900, "stock": 500}}

    order_queue = []

    customers = set()

    while True:
        print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
        user_dir_1st_input = input("""\nWelcome to Apple.com, would you like to:

    1. Go to store
    2. Enter password (if admin)

Please input the number associated with your choice (q to quit): """)
        if user_dir_1st_input == "q":
            print("\n Thank you for visiting Apple. We hope to see you again soon.")
            return

        try:
            user_1st_dir = int(user_dir_1st_input)
        except ValueError:
            print("\n Please input a number or 'q' to quit.")
            continue


        if user_1st_dir == 1:   # Now in the user section
            while True:
                print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
                customer_dir_input = input("""\nWelcome to the Apple Store, would you like to:

    1. Place an order
    2. View our inventory

Please input the number associated with your choice (e to exit): """)
                if customer_dir_input == "e":
                    print("\nYou are exiting to the main menu...")
                    break
                try:
                    customer_dir = int(customer_dir_input)
                except ValueError:
                    print("Please input a number.")
                    continue

                if customer_dir == 1:
                    placeorder_results = place_order(inventory) # Unpacking one variable in the case that the function returns None
                    if placeorder_results == None:
                        continue                    # Booting user up a level if e pressed

                    user_order, username = placeorder_results   # Unpacking that one variable in the case function returned values

                    if user_order is not None:
                        order_queue.append(user_order)
                        customers.add(username)


                elif customer_dir == 2:
                    show_inventory(inventory)


        if user_1st_dir == 2: # Now in the admin section
            while True:
                password = input("Input your password (e to exit): ")

                if password == "e":
                    print("Returning to the main menu.")
                    break

                if password == "ecomscript105":
                    while True:
                        admin_dir_input = input("""\nWelcome Admin! Would you like to:

1. View customer queue
2. View our inventory
3. View customers

Please input the number associated with your choice: (e to exit)""")

                        if admin_dir_input == "e":
                            break

                        try:
                            admin_dir = int(admin_dir_input)
                        except ValueError:
                            print("Please input a number or e to exit")
                            continue

                        if admin_dir == 1:
                            print(order_queue)

                        if admin_dir == 2:
                            show_inventory(inventory)

                        if admin_dir == 3:
                            print(customers)

                else:
                    print("Please input the correct password.")
                    continue



main()
