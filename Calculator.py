def main():

    # Read the operator
    op = input("Enter an operator (+, -, *, /): ")

    # Read the two numbers
    a = float(input("Enter first operand: "))
    b = float(input("Enter second operand: "))

    res = None

    # Switch-case equivalent using if-elif
    if op == '+':
        res = a + b

    elif op == '-':
        res = a - b

    elif op == '*':
        res = a * b

    elif op == '/':
        if b != 0:
            res = a / b
        else:
            print("Error! Division by zero")

    else:
        print("Error! Incorrect Operator Value")

    # Print result if valid
    if res is not None:
        print(f"{res:.2f}") # this res:.2f indicates the till which decimal point it will print it


# Program start
if __name__ == "__main__": 
    main()
