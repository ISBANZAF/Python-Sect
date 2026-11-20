import json

def Load_Books():
    with open("liberary.json", "r") as file:
        return json.load(file)



def Load_members():
    with open("members.json", "r") as file:
        return json.load(file)

def Load_Borrowed():
    with open("borrowed.json", "r") as file:
        return json.load(file)
        



def Add_student():

    name = input("Enter your name  ")

    members = Load_members()
    to_add = {
        "name": name,
        "id": len(members)
    }

    members[len(members)] = to_add

    with open("members.json", "w") as file:
        json.dump(members, file, indent=2)
    print(f"You're now officialy A MEMBER of our library\nYour id number is {len(members)-1}")


def Borrow():
    members = Load_members()
    Books = Load_Books()
    borrows = Load_Borrowed()
    id = members.keys()
    novel = Books.keys()

    user_id = input("Input Your ID Number:  ")

    if user_id in id:
        user_name = input("Input Your Name:  ")
        if user_name == members[user_id]["name"]:
            to_borrow = input("Input Book ISBN Number:  ")
            if to_borrow in novel:
                if Books[to_borrow]["available"] == True:
                    print(f"You've Successfully Borrowed The book {Books[to_borrow]["title"]}")
                    Books[to_borrow]["available"] = False
                    borrows[to_borrow] = {
                        "user": members[user_id],
                        "book": Books[to_borrow]
                    }
                    with open("borrowed.json", "w") as file:
                        json.dump(borrows, file, indent=2)
                else:
                    print("Sorry, Book is currently lent out")
                    return
            else:
                print("Sorry We do not have the book You Request for in our library")
                return
        else:
            print("wrong username for the id you input")
            return
    else:
        print("User does not Exist!")
    with open("liberary.json", "w") as f:
        json.dump(Books, f, indent=2)


def Return():
    borrowed_books = Load_Borrowed()
    books = Load_Books()

    to_return = input("Input ISBN for the book you want to return:  ")
    user_id = int(input("Input your id number:  "))

    if to_return in borrowed_books.keys():
        if user_id == borrowed_books[to_return]["user"]["id"]:

            books[to_return]["available"] = True
            with open("liberary.json", "w") as file:
                json.dump(books, file, indent=2)

            del borrowed_books[to_return]
            with open("borrowed.json", "w") as f:
                json.dump(borrowed_books, f, indent=2)


            print(f"You've Successfully Return the book {books[to_return]["title"]}")
        else :
            print(f"The Book with ISBN {to_return} was not lent to you")
            return
    else:
        print("The Book you want to return was never Borrowed!")
        return


def Add_Book():
    users = Load_members()
    books = Load_Books()

    id = input("Input your Id: ")
    if id in users.keys():
        user = input("Input Your username: ")
        if user == users[id]["name"]:
                name = input("Input Book title: ")
                author = input("Input Author of the book:  ")
                books[100000 + (len(books)+1)] = {
                    "title": name,
                    "author": author,
                    "isbn": 100000 + (len(books)+1),
                    "available": True
                }

                with open("liberary.json", "w") as file:
                    json.dump(books, file, indent=2)
                print(f'You have successfully added the book "{name}" to our library')
        else:
            print("The id number you entered does not belong to this username!")
    else:
        print("there's no user with the id number you entered!")
        
    
    
                


def main():
    while True:
        try:
            option = int(input(f'''====Choose an option====
    [1] Borrow From library
    [2] Return to Library
    [3] View Book Available in library
    [4] Join Membership
    [5] Add Book To Library
    [6] Exit
    input option here: '''))

            match option:
                case 1:
                    Borrow()

                case 2:
                    Return()

                case 3:
                    books = Load_Books()
                    for i in books.keys():
                        print(books[i])
                        print("\n")

                case 4:
                    Add_student()

                case 5:
                    Add_Book()
                case 6:
                    print("Goodbye!")
                    break

                case _:
                    print("Invalid option. Please choose a number from 1 to 6.\n")

        except (ValueError, TypeError):
            print("Invalid option. Please choose a number from 1 to 8.\n")


if __name__ == "__main__":
    main()

