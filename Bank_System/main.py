import json

class Customer:

    def __init__(self, acctnum: int, username: str, password: str, balance: int, history: dict):
         self.AccountNumber = acctnum
         self.username = username
         self.password = password
         self.balance = balance
         self.history = history


    def Deposit(self):
        try:
            Amount = int(input("Enter Amount You want to Deposit: "))
        except ValueError:
            print("Enter A Valid Amount")
            return

        password = input("Input Your password: ")

        if password != self.password:
            print("Wrong Password!")
            return
        else:
            self.balance += Amount
            print(f'{Amount} Succesfully deposited into your Account')

            hstr = {
                "status": "Deposit",
                "amount": Amount
            }

            self.history[len(self.history)] = hstr


    def withdraw(self):
        try:
             amount = int(input("Enter Amount you wish to withdraw:  "))
        except ValueError:
            print("Input Valid Amount")
            return

        if amount > self.balance:
            print("Insufficient Fund!")
            return

        password = input("Input Your Password:  ")

        if password != self.password:
            print("Wrong Password!") 
        else:
            self.balance -= amount

            hstr = {
                "status": "Withdraw",
                "amount": amount
            }

            self.history[len(self.history)] = hstr

            print(f"{amount} Successfully Withdrawn from your account")


    def Check_Balance(self):
        print(f'Current Balance: {self.balance}')

    def Transfer(self):
        reciever = (input("Input Reciever Account Number:  "))
        users = Load_Users()

        keys = users.keys()
        if reciever in keys:
            amount = int(input("Input Amount You want to Transfer:  "))
            password = input("Enter Your Password: ")
            if password != self.password:
                print("Wrong Password")
            if amount > self.balance:
                print("Insufficient Balance!")
            else:
                self.balance -= amount
                users[reciever]["balance"] += amount
                with open("Customer.json", "w") as file:
                    json.dump(users, file, indent=2)
        else:
            print("Account Doesn't Exist")

def Load_Users():
     with open("Customer.json", "r") as file:
          return json.load(file)       


def Add_Account():
    users = Load_Users()

    username = input("Input Your Full Name: ")
    password = input("Create a Password\nLeast of 6 Characters:  ")

    acct_num = 1435870000 + len(users)
    balance = 0

    if len(password) < 6:
        print("Password must be up to 6 characters!")
        return

    account = {
        "username": username,
        "password": password,
        "account number": acct_num,
        "balance": balance,
        "history": {}
     }

    users[acct_num] = account

    with open("Customer.json", "w") as file:
          json.dump(users, file, indent=2)

    print(f"You've Succesfully Created an Account.\nYour Account Number is {acct_num}")


def main():

    while True:

        accounts = Load_Users()

        section = int(input(
            "[1] Sign In\n"
            "[2] Create Account\n"
            "[3] Exit\n"
            "Input option:  "
        ))

        match section:

            case 1:

                print(f"=====Sign Into Your Account=====\n\n")

                while True:

                    acctnum = input("Input Your Account Number:  ")

                    keys = accounts.keys()

                    if acctnum in keys:

                        user = Customer(
                            accounts[acctnum]["account number"],
                            accounts[acctnum]["username"],
                            accounts[acctnum]["password"],
                            accounts[acctnum]["balance"],
                            accounts[acctnum]["history"]
                        )

                        password = input("Input Your Password:  ")

                        if password != accounts[acctnum]["password"]:
                            print("Wrong password!")
                            print("Please try again.\n")
                            continue

                        else:
                            print(f"-----Log In Successfull-----\n__Welcome {accounts[acctnum]["username"]}__")

                            while True:

                                option = int(input(f'''
[1] Deposit
[2] Withdraw
[3] Check Balance
[4] History
[5] Transfer
[6] Exit
Input option: '''))

                                match option:

                                    case 1:
                                        user.Deposit()

                                        with open("Customer.json", "w") as file:
                                            accounts[acctnum] = {
                                                "username": user.username,
                                                "password": user.password,
                                                "account number": user.AccountNumber,
                                                "balance": user.balance,
                                                "history": user.history
                                            }

                                            json.dump(accounts, file, indent=2)


                                    case 2:
                                        user.withdraw()

                                        with open("Customer.json", "w") as file:
                                            accounts[acctnum] = {
                                                "username": user.username,
                                                "password": user.password,
                                                "account number": user.AccountNumber,
                                                "balance": user.balance,
                                                "history": user.history
                                            }

                                            json.dump(accounts, file, indent=2)


                                    case 3:
                                        user.Check_Balance()

                                    case 5:
                                        user.Transfer()


                                    case 4:
                                        keys = user.history.keys()
                                        for i in keys:
                                            print(user.history[i])

                                    case 6:
                                        break
                            break

                    else:
                        print("User Does Not Exist")
                        print("Please try again.\n")


            case 2:

                Add_Account()


            case 3:

                print("Goodbye!")
                break


            case _:

                print("Choose a Valid Option")


if __name__ == "__main__":
     main()