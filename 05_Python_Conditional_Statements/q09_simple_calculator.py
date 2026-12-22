# 9. Simple calculator (add, subtract, multiply, divide).

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ").strip()
num2 = float(input("Enter second number: "))

if operator == "+":
    print(f"Result: {num1 + num2}")
elif operator == "-":
    print(f"Result: {num1 - num2}")
elif operator == "*":
    print(f"Result: {num1 * num2}")
elif operator == "/":
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print(f"Result: {num1 / num2}")
else:
    print("Invalid operator.")
