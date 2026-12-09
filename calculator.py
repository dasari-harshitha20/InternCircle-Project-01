# Project 01: Interactive Calculator & Unit Converter

# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# 1. Safe Number Input
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


# 2. Addition
def add(a, b):
    return a + b


# 3. Subtraction
def subtract(a, b):
    return a - b


# 4. Multiplication
def multiply(a, b):
    return a * b


# 5. Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# 6. KM to Miles
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


# 7. Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


# 8. KG to Pounds
def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# 9. Currency Converter
def currency_converter():

    print("\n1. INR to USD")
    print("2. USD to INR")

    choice = input("Choose conversion: ").strip()

    if choice not in ("1", "2"):
        print("Invalid choice!")
        return

    amount = read_number("Enter amount: ")
    rate = read_number("Enter INR value of 1 USD: ")

    if rate <= 0:
        print("Exchange rate must be positive.")
        return

    if choice == "1":
        print("USD:", amount / rate)

    else:
        print("INR:", amount * rate)


# 10. Unit Converter
def unit_converter():

    while True:

        print("\n===== UNIT CONVERTER =====")
        print("1. KM to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. KG to Pounds")
        print("4. Currency Converter")
        print("5. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometers: ")
            print("Miles:", km_to_miles(km))

        elif choice == "2":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# 11. Main Function
def main():

    while True:

        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "6":
            print("Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":
            unit_converter()

        else:
            print("Please choose between 1 and 6.")


# Program Execution
if __name__ == "__main__":
    main()