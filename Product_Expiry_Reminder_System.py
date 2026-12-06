from datetime import datetime, date

print("Product Expiry Reminder System")

products = []
dates = []

while True:

    print("\n1. Enter Product")
    print("2. Search Product")
    print("3. View All Products")
    print("4. Show Expired Products")
    print("5. Update Product")
    print("6. Delete Product")
    print("7. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        name = input("Enter product name: ")
        expiry_date = input("Enter expiry date (YYYY-MM-DD): ")

        try:
            datetime.strptime(expiry_date, "%Y-%m-%d")

            products = products + [name]
            dates = dates + [expiry_date]

            print("Product Added")

        except ValueError:
            print("Invalid Date Format")

    elif ch == "2":
        name = input("Enter product name: ")

        if name in products:
            i = products.index(name)
            print("Product Found")
            print("Expiry Date:", dates[i])
        else:
            print("Product Not Found")

    elif ch == "3":
        print("All Products:")

        for i in range(len(products)):
            print(products[i], dates[i])

        if len(products) == 0:
            print("No Products Available")

    elif ch == "4":
        print("Expired Products:")

        found = False

        for i in range(len(products)):
            expiry = datetime.strptime(dates[i], "%Y-%m-%d").date()

            if expiry < date.today():
                print(products[i], dates[i])
                found = True

        if found == False:
            print("No Expired Products")

    elif ch == "5":
        name = input("Enter product name to update: ")

        if name in products:
            i = products.index(name)

            new_name = input("Enter new product name: ")
            new_date = input("Enter new expiry date (YYYY-MM-DD): ")

            try:
                datetime.strptime(new_date, "%Y-%m-%d")

                products[i] = new_name
                dates[i] = new_date

                print("Product Updated")

            except ValueError:
                print("Invalid Date Format")

        else:
            print("Product Not Found")

    elif ch == "6":
        name = input("Enter product name to delete: ")

        if name in products:
            i = products.index(name)

            products.pop(i)
            dates.pop(i)

            print("Product Deleted")

        else:
            print("Product Not Found")

    elif ch == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")

print("Program Ended")
