num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
operation = input("Choose your operation (* + - /):")
if operation == "+":
    result = num1 + num2
    print("Result:", result)
elif operation == "-":
    result = num1 - num2
    print("Result:", result)
elif operation == "*":
    result = num1 * num2
    print("Result:", result)

elif operation == "/":
    if num2 == 0:
        print("Cannot be divisible.")
    else:
        result = num1 / num2
        print("Result:", result)
else:
    print("Incorrect operation.")