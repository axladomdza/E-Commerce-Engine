from operator import add


def place_order(inv):
    username = get_username()
    print(f"\nWelcome {username}! Here is the selection of products here at Apple:")
    while True:# PRODUCT SELECTION LOOP
        print("\n")

        show_inventory(inv)

        order_num_input = input('Which product would you like to order? (Input the product number) (e to exit):  ')

        if order_num_input == ("e"):    # Exiting "place_order" func
            return None, None
        # User input error checking
        try:
            order_num = int(order_num_input)
        except ValueError:
            print("\nPlease select a number or 'e' to exit")
            continue
        # Exception Handling
        if order_num in inv:
            print("\nProduct found.")
        else:
            print("\nPlease input a number from the list of products.")
            continue

        # User selects quantity
    sel_prod, user_units, user_prod = select_quantity(inv, order_num)

        # Get first 3 vars from sub func, and username from function
    user_order, username = confirm_order(sel_prod, user_prod, user_units, username)



        # Describing user's choice
        if order_yn == "n":
                    break

        else:
                    print("\nPlease enter either y or n")

def manage_stock(action_num, quantity, product):
    if quantity < 0:
        print("Order quantities cannot be 0")
        result = "Error"
        return result

    # Action 1 equals add, action 2 equals subtract
    if action_num == 1: # The adding function
        product["stock"] = product["stock"] + quantity
        return

    if action_num == 2: # The subtraction function
        # Error checking quantity
        if product["stock"] < quantity:
            print("Quantitiy is greater than existing stock")
            result = "Error"
            return result

        product["stock"] = product["stock"] - quantity
        return

# WORK ON THIS NEXT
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
            result = manage_stock(2, user_units, sel_prod)

            #Getting results back from function
            if result == "Error":
                print("Please enter a different amount of units.")
                break

            print(f"\nOrder for {user_prod["model"]} placed. Thank you {username}!")
            user_order = (username, user_prod, user_units, ({user_prod['price'] * user_units}))

            return user_order, username



def select_quantity(inventory, order_num):
    sel_prod = inventory[order_num]
    user_prod = sel_prod.copy()

    while True:
        # User orders amount of units and sees stock price
        user_units_input = input(f"\nHow many units would you like to buy? There are {user_prod["stock"]} units in stock. (Enter a number): ")
        try:
            user_units = int(user_units_input)
        except ValueError:
            print("Please select a number.")
            continue

        if user_units > user_prod["stock"]:
            print("You have ordered above the current quantity. Please order within the available quantity")
            continue
        if user_units <= 0:
            print("Quantities cannot be equal to or less than 0. Please order within the available quantity.")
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
                    user_order, username = place_order(inventory)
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
