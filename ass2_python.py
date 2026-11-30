#Task 1: Utility Functions

def add_numbers(a, b):
    return a + b


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


def divide_numbers(a, b):
    if b == 0:
     return "Division by zero is not allowed"
    return a / b



#Task 2: Discount Calculator

def apply_discount(price, discount_rate):
    calculate = lambda price, discount_rate: price - (price*discount_rate /100)

    final_price = calculate(price,discount_rate)

    return final_price


price = float(input("Enter the price: "))

discount_rate = 10

result = apply_discount(price, discount_rate)

print("price after discount: ", result)



#Task 3: Console Calculator


def add_numbers(a, b):
    return a + b


def subtract_numbers(a, b):
    return a - b


def multiply_numbers(a, b):
    return a * b


def divide_numbers(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def calculator():
    while True:
        print("\n--- Calculator ---")
        print("1-Addition")
        print("2-Subtraction")
        print("3-Multiplication")
        print("4-Division")
        print("5-Exit")

        choice = input("Choose an operation: ")

        if choice == "5":
            print("Calculator closed.")
            break

        if choice not in ["1", "2", "3", "4"]:
            print("invalid choice try again")
            continue

        try:
            fnum = float(input("enter first number: "))
            snum = float(input("enter second number: "))

        except ValueError:
            print("invalid input enter numbers only")
            continue

        if choice == "1":
            print("result:", add_numbers(fnum,snum))

        elif choice == "2":
            print("result:", subtract_numbers(fnum,snum))

        elif choice == "3":
            print("result:", multiply_numbers(fnum,snum))

        elif choice == "4":
            print("result:", divide_numbers(fnum,snum))


calculator()