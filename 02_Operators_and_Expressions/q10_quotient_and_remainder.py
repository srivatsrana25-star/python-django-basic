# 10. Divide two numbers and print the quotient and remainder separately.

dividend = int(input("Enter dividend (integer): "))
divisor = int(input("Enter divisor (integer): "))

if divisor == 0:
    print("Cannot divide by zero.")
else:
    quotient = dividend // divisor
    remainder = dividend % divisor
    print(f"Quotient  = {quotient}")
    print(f"Remainder = {remainder}")
