def main():
    while True:     
        try:
            num1 = int(input("enter a number! "))
        except ValueError:
            print("pls enter a valid number")
            return
        
        
        option = int(input('''
    choose whaht to do
    [1]Add
    [2]Sub
    [3]divide
    [4]multiply  '''))
        try:
            num2 = int(input("enter second number "))
        except ValueError:
            print("pls enter a valid number")
            return
         
        while option not in (1,2,3,4) :
            option = int(input("pls choose from the option provided"))

        if option == 1:
            print(f"your answer is {add(num1, num2)}")
        elif option == 2:
            print(f"your answer is {subtract(num1, num2)}")
        elif option == 3:
            print(f"your answer is {division(num1, num2)}")
        elif option == 4:
            print(f"your answer is {multiply(num1, num2)}") 

        retry = input("Calculate? (y/n)")
        while retry.lower() not in ("n", "no", "y", "yes"):
            retry = input("pls enter a valid option")  
        if retry.lower() == "n" or retry.lower() == "no":
            break

def add(num1, num2):    
    return num1 + num2
def subtract(num1, num2):
    return num1 - num2
def division(num1, num2):
    return num1 / num2
def multiply(num1, num2):
    return num1 * num2

if __name__ == "__main__":
    main()
