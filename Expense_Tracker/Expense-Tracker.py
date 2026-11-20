import json

class Tracker:
    def View_Expense():
        with open("str.json", "r") as file:
            return json.load(file)

    def Add_Expense():
        try:
            amount = int(input("Enter Amount"))
        except ValueError:
            print("Input Must be a number")

        category = input("Enter Category")
        description = input("Add Description")
        To_Load = {
            "amount": amount,
            "category": category,
            "description": description
        }

        all = Tracker.View_Expense()

        all.append(To_Load)

        with open("str.json", "w") as file:
            json.dump(all, file, indent=2)

    def Calculate_Total():
        file = Tracker.View_Expense()
        Total = 0
        for expense in file:
            Total += expense["amount"]
        return Total


def main():
    option = input(f'''===== EXPENSE TRACKER =====

1. Add expense
2. View expenses
3. Calculate total
4. Exit

Choose an option:''')

    match int(option):
            case 1:
                Tracker.Add_Expense()
                print("Expense succesfully Added")
            case 2:
                print(Tracker.View_Expense())
            case 3:
                print(f"Total Expenses Sums up to {Tracker.Calculate_Total()}")
            case 4:
                return
            case _:
                print("Choose A Valid Option")
    main()


if __name__ == "__main__":
    main()

