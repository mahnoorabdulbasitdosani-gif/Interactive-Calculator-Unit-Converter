
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number.")


def calculator():
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        return

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            print("Result:", num1 / num2)


def unit_converter():
    print("\n1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Choose a conversion: ")

    if choice == "1":
        km = get_number("Enter kilometers: ")
        miles = km * 0.621371
        print("Miles:", round(miles, 2))

    elif choice == "2":
        celsius = get_number("Enter temperature in Celsius: ")
        fahrenheit = (celsius * 9 / 5) + 32
        print("Fahrenheit:", round(fahrenheit, 2))

    else:
        print("Invalid choice!")


def currency_converter():
    print("\n1. USD to PKR")
    print("2. PKR to USD")

    choice = input("Choose a conversion: ")

    if choice == "1":
        usd = get_number("Enter amount in USD: ")
        rate = get_number("Enter current exchange rate: ")

        if rate <= 0:
            print("Invalid exchange rate!")
        else:
            pkr = usd * rate
            print("Amount in PKR:", round(pkr, 2))

    elif choice == "2":
        pkr = get_number("Enter amount in PKR: ")
        rate = get_number("Enter current exchange rate: ")

        if rate <= 0:
            print("Invalid exchange rate!")
        else:
            usd = pkr / rate
            print("Amount in USD:", round(usd, 2))

    else:
        print("Invalid choice!")


while True:
    print("\n===== Calculator & Converter =====")
    print("1. Basic Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()

    elif choice == "2":
        unit_converter()

    elif choice == "3":
        currency_converter()

    elif choice == "4":
        print("Thank you for using the program!")
        break

    else:
        print("Please select a valid option.")
