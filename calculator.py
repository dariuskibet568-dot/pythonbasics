def get_number(message):
    while True:
        value = input(message)

        try:
            return float(value)   # converts to number
        except ValueError:
            print("❌ Invalid input! Enter numbers only.")

num1 = get_number("Enter first number: ")
num2 = get_number("Enter second number: ")

operation = input("Choose operation (+, -, *, /): ")

if operation == "+":
    print("Result:", num1 + num2)

elif operation == "-":
    print("Result:", num1 - num2)

elif operation == "*":
    print("Result:", num1 * num2)

elif operation == "/":
    if num2 == 0:
        print("❌ Cannot divide by zero")
    else:
        print("Result:", num1 / num2)

else:
    print("❌ Invalid operation")
