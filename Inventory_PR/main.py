import json

class Product:
    def __init__(self, id, name, price, quantity, category):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def Price_Modification(self):
        while True:
            try:
                to_do = int(input("Input New Price for Your Product: "))
                if to_do < 0:
                    print("Price cannot be negative!")
                    continue
                self.price = to_do
                print(f"New Price set For {self.name}: {self.price}\n")
                break
            except ValueError:
                print("Please enter a valid number!")

    def Quantity_Modification(self):
        while True:
            try:
                to_do = int(input("Input Amount Of Quantity to Be Restock: "))
                if to_do <= 0:
                    print("Quantity must be greater than zero!")
                    continue

                self.quantity += to_do
                print(f"New Stock: {to_do}\nNew Quantity: {self.quantity}\n")
                break
            except ValueError:
                print("Please enter a valid number!")

    def Name_modification(self):
        name = input("Enter New Product Name: ")
        print(f'Product Name successfully updated from {self.name} to {name}\n')
        self.name = name

    def Category_Modification(self):
        categ = input("Enter New Category: ")
        print(f"Product Category successfully updated from {self.category} to {categ}\n")
        self.category = categ


def Load_products():
    with open("stock.json", "r") as file:
        return json.load(file)


def Add_product():
    products = Load_products()

    name = input("Enter Product Name: ")
    
    if name in products:
        print("Product already exists!")
        return

    while True:
        try:
            price = int(input("Enter Product Price: "))
            if price < 0:
                print("Price cannot be negative!")
                continue
            break
        except ValueError:
            print("Please enter a valid number!")

    while True:
        try:
            quantity = int(input("Enter Product Quantity: "))
            if quantity < 0:
                print("Quantity cannot be negative!")
                continue
            break
        except ValueError:
            print("Please enter a valid number!")

    category = input("Enter Product Category: ")

    new = {
        "id": 1000 + len(products),
        "name": name,
        "price": price,
        "quantity": quantity,
        "category": category
    }

    products[name] = new

    with open("stock.json", "w") as file:
        json.dump(products, file, indent=2)

    print("Product Successfully Added\n")


def Search_Product():
    products = Load_products()
    option = input("Input Name Of Product: ")

    found = False

    for i in products.keys():
        if option.lower() == products[i]["name"].lower():
            print(f'''
The Product You Searched for is:
    ID: {products[i]["id"]}
    NAME: {products[i]["name"]}
    PRICE: {products[i]["price"]}
    QUANTITY: {products[i]["quantity"]}
    CATEGORY: {products[i]["category"]}
''')
            found = True
            break

    if not found:
        print("Product does not exist in the inventory!\n")


def Remove_Product():
    name = input("Enter product Name To Remove: ")

    products = Load_products()

    if name in products.keys():
        del products[name]

        with open("stock.json", "w") as file:
            json.dump(products, file, indent=2)

        print("Product successfully removed!\n")
    else:
        print("Product does not exist in the inventory!\n")


def Update_product():
    pr = Load_products()
    name = input("Enter Product name: ")

    if name in pr.keys():

        while True:
            try:
                option = int(input(f'''
What Would You Like To Update?

1. Name
2. Price
3. Quantity
4. Category

Option here: '''))

                if option not in range(1, 5):
                    print("Invalid option! Choose between 1 and 4.\n")
                    continue

                break

            except ValueError:
                print("Please enter a valid number!\n")

        new = Product(
            pr[name]["id"],
            pr[name]["name"],
            pr[name]["price"],
            pr[name]["quantity"],
            pr[name]["category"]
        )

        match option:
            case 1:
                new.Name_modification()
            case 2:
                new.Price_Modification()
            case 3:
                new.Quantity_Modification()
            case 4:
                new.Category_Modification()

        new_pr = {
            "id": new.id,
            "name": new.name,
            "price": new.price,
            "quantity": new.quantity,
            "category": new.category
        }

        if name != new.name:
            del pr[name]

        pr[new.name] = new_pr

        with open("stock.json", "w") as file:
            json.dump(pr, file, indent=2)

        print("Product successfully updated!\n")

    else:
        print("Product Does not exist in the Inventory!\n")


def main():
    while True:
        try:
            option = int(input(f'''
====== INVENTORY SYSTEM =======

[1] Add Product
[2] View All Products
[3] Search Product
[4] Update Product
[5] Remove Product
[6] Exit

Option here: '''))

            match option:
                case 1:
                    Add_product()

                case 2:
                    pr = Load_products()

                    if not pr:
                        print("Inventory is empty!\n")
                    else:
                        for i in pr.keys():
                            print(f'''
    ID: {pr[i]["id"]}
    NAME: {pr[i]["name"]}
    PRICE: {pr[i]["price"]}
    QUANTITY: {pr[i]["quantity"]}
    CATEGORY: {pr[i]["category"]}
''')

                case 3:
                    Search_Product()

                case 4:
                    Update_product()

                case 5:
                    Remove_Product()

                case 6:
                    print("Exiting Inventory System. Goodbye!")
                    break

                case _:
                    print("Invalid option! Choose between 1 and 6.\n")

        except ValueError:
            print("Invalid input! Please enter a number.\n")


if __name__ == "__main__":
    main()