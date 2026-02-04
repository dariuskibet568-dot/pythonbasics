#programm that allows user to enter random number ad check whether number is even or odd

# Program to check if a number is even or odd

number = int(input("Enter a number: "))

if number == 0:
    print("The number is NEUTRAL")
elif number % 2 == 0:
    print("The number is EVEN")
else:
    print("The number is ODD")
