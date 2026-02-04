def get_number():
    while True:
        value = input("Enter a number (or type 'done' to finish): ")

        if value.lower() == "done":
            return None

        try:
            return float(value)
        except ValueError:
            print("❌ Invalid input! Numbers only.")


print("=== Sequence Calculator ===")
print("Type numbers one by one. Type 'done' when finished.\n")

numbers = []

while True:
    num = get_number()
    if num is None:
        break
    numbers.append(num)

if len(numbers) < 2:
    print("❌ Enter at least two numbers!")
    exit()

operation = input("Choose operation (+, -, *, /): ")

result = numbers[0]

for n in numbers[1:]:
    if operation == "+":
        result += n
    elif operation == "-":
        result -= n
    elif operation == "*":
        result *= n
    elif operation == "/":
        if n == 0:
            print("❌ Cannot divide by zero")
            exit()
        result /= n
    else:
        print("❌ Invalid operation")
        exit()

print("\n✅ Numbers entered:", numbers)
print("🎯 Final result:", result)
