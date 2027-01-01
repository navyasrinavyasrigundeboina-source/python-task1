
# INVENTORY MANAGEMENT SYSTEM

# Empty list to store products
products = []


# Function to add product
def add_product():

    print("\n--- ADD PRODUCT ---")

    name = input("Enter product name: ")

    quantity = int(input("Enter quantity: "))

    price = float(input("Enter price: "))

    if name == "":
        print("Product name cannot be empty!")

    elif quantity < 0 or price < 0:
        print("Quantity and price cannot be negative!")

    else:

        product = {
            "name": name,
            "quantity": quantity,
            "price": price
        }

        products.append(product)

        print("Product added successfully!")


# Function to display products
def display_products():

    print("\n--- PRODUCT LIST ---")

    if len(products) == 0:

        print("No products available!")

    else:

        for product in products:

            print("Name:", product["name"])
            print("Quantity:", product["quantity"])
            print("Price:", product["price"])
            print("-------------------")


# Function to search product
def search_product():

    print("\n--- SEARCH PRODUCT ---")

    name = input("Enter product name: ")

    found = False

    for product in products:

        if product["name"].lower() == name.lower():

            print("Product Found!")
            print("Name:", product["name"])
            print("Quantity:", product["quantity"])
            print("Price:", product["price"])

            found = True

    if found == False:

        print("Product not found!")


# Function to update stock
def update_stock():

    print("\n--- UPDATE STOCK ---")

    name = input("Enter product name: ")

    for product in products:

        if product["name"].lower() == name.lower():

            quantity = int(input("Enter new quantity: "))

            if quantity < 0:

                print("Quantity cannot be negative!")

            else:

                product["quantity"] = quantity

                print("Stock updated successfully!")

            return

    print("Product not found!")


# Function to delete product
def delete_product():

    print("\n--- DELETE PRODUCT ---")

    name = input("Enter product name: ")

    for product in products:

        if product["name"].lower() == name.lower():

            products.remove(product)

            print("Product deleted successfully!")

            return

    print("Product not found!")


# Function to generate report
def generate_report():

    print("\n--- INVENTORY REPORT ---")

    total_products = len(products)

    total_quantity = 0

    total_price = 0

    for product in products:

        total_quantity += product["quantity"]

        total_price += (
            product["quantity"] * product["price"]
        )

    print("Total Products:", total_products)

    print("Total Quantity:", total_quantity)

    print("Total Inventory Value:", total_price)


# Main program
while True:

    print("\n==============================")

    print(" INVENTORY MANAGEMENT SYSTEM")

    print("==============================")

    print("1. Add Product")

    print("2. Display Products")

    print("3. Search Product")

    print("4. Update Stock")

    print("5. Delete Product")

    print("6. Generate Report")

    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_product()

    elif choice == "2":

        display_products()

    elif choice == "3":

        search_product()

    elif choice == "4":

        update_stock()

    elif choice == "5":

        delete_product()

    elif choice == "6":

        generate_report()

    elif choice == "7":

        print("Thank you!")

        break

    else:

        print("Invalid choice! Please try again.")
