
# Command-Line Calculator and Unit Converter

def calculator():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    op = input("Enter operation (+, -, *, /): ")

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid operation!")


def converter():
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. KM to Miles")
    print("4. Miles to KM")
    print("5. KG to Pounds")
    print("6. Pounds to KG")

    choice = input("Choose conversion: ")
    value = float(input("Enter value: "))

    if choice == "1":
        print("Result:", (value * 9/5) + 32)
    elif choice == "2":
        print("Result:", (value - 32) * 5/9)
    elif choice == "3":
        print("Result:", value * 0.621371)
    elif choice == "4":
        print("Result:", value / 0.621371)
    elif choice == "5":
        print("Result:", value * 2.20462)
    elif choice == "6":
        print("Result:", value / 2.20462)
    else:
        print("Invalid choice!")


while True:
    try:
        print("\n--- MAIN MENU ---")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()
        elif choice == "2":
            converter()
        elif choice == "30":
            print("Thank you!")
            break
        else:
            print("Invalid menu choice!")

    except ValueError:
        print("Please enter a valid number!")
