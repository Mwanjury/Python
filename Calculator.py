# Simple calculator program

FirstNUM= float(input("Enter the first number: "))
SecondNUM= float(input("Enter the second number: "))
operation = input("Enter an operation (+, -, *, /): ")

if operation == '+':
    result = FirstNUM + SecondNUM
    print(f"{FirstNUM} + {SecondNUM} = {result}")
elif operation == '-':
    result = FirstNUM - SecondNUM
    print(f"{FirstNUM} - {SecondNUM} = {result}")
elif operation == '*':
    result = FirstNUM * SecondNUM
    print(f"{FirstNUM} * {SecondNUM} = {result}")
elif operation == '/':
    if SecondNUM != 0:
        result = FirstNUM / SecondNUM
        print(f"{FirstNUM} / {SecondNUM} = {result}")
    else:
        print("Cannot divide by zero.")
else:
    print("Invalid operation. Please enter +, -, *, or /.")