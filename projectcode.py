print("Product Expiry Reminder System")

products = []
dates = []

choice = "Yes"

while choice == "Yes":

    print("1. Add Product")
    print("2. Search Product")
    print("3. View Status")
    print("4. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        name = input("Enter product name: ")
        date = input("Enter expiry date: ")

        products = products + [name]
        dates = dates + [date]

        print("Product Added")

    elif ch == "2":
        name = input("Enter product name: ")

        if name in products:
            print("Product Found")
            print("Expiry Date:", dates[products.index(name)])
        else:
            print("Product Not Found")

    elif ch == "3":
        print("Product Status:")

        for i in range(len(products)):
            print(products[i], dates[i])

    elif ch == "4":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

    choice = input("Continue? Yes or No: ")

print("Program Ended")
