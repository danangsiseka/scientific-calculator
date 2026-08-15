"""
Scientific Calculator
Version : 1.0.0
Author  : Danang Siseka

A command-line scientific calculator built with Python.
Supports basic arithmetic and common scientific operations.
"""

import math


def display_menu():
    """Display the calculator menu."""
    print("\n========== SCIENTIFIC CALCULATOR ==========")
    print("1.  Addition (+)")
    print("2.  Subtraction (-)")
    print("3.  Multiplication (*)")
    print("4.  Division (/)")
    print("5.  Power (^)")
    print("6.  Modulus (%)")
    print("7.  Square Root (√)")
    print("8.  Sine (sin)")
    print("9.  Cosine (cos)")
    print("10. Tangent (tan)")
    print("11. Logarithm (log)")
    print("12. Natural Logarithm (ln)")
    print("13. Factorial (!)")
    print("14. Pi (π)")
    print("15. Euler's Number (e)")
    print("16. Exit")


def get_number(prompt):
    """Prompt the user until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def calculate(choice):
    """Perform the selected calculation."""

    if choice == "1":
        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")
        return num1 + num2

    if choice == "2":
        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")
        return num1 - num2

    if choice == "3":
        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")
        return num1 * num2

    if choice == "4":
        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")

        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero.")

        return num1 / num2

    if choice == "5":
        base = get_number("Enter base     : ")
        exponent = get_number("Enter exponent: ")
        return base ** exponent

    if choice == "6":
        num1 = get_number("Enter first number : ")
        num2 = get_number("Enter second number: ")

        if num2 == 0:
            raise ZeroDivisionError("Cannot use zero as the divisor.")

        return num1 % num2

    if choice == "7":
        num = get_number("Enter number: ")

        if num < 0:
            raise ValueError("Cannot calculate the square root of a negative number.")

        return math.sqrt(num)

    if choice == "8":
        angle = get_number("Enter angle in degrees: ")
        return math.sin(math.radians(angle))

    if choice == "9":
        angle = get_number("Enter angle in degrees: ")
        return math.cos(math.radians(angle))

    if choice == "10":
        angle = get_number("Enter angle in degrees: ")

        if math.isclose(math.cos(math.radians(angle)), 0, abs_tol=1e-12):
            raise ValueError("Tangent is undefined at this angle.")

        return math.tan(math.radians(angle))

    if choice == "11":
        num = get_number("Enter number: ")

        if num <= 0:
            raise ValueError("Logarithm is only defined for positive numbers.")

        return math.log10(num)

    if choice == "12":
        num = get_number("Enter number: ")

        if num <= 0:
            raise ValueError("Natural logarithm is only defined for positive numbers.")

        return math.log(num)

    if choice == "13":
        num = get_number("Enter a non-negative integer: ")

        if num < 0 or not num.is_integer():
            raise ValueError("Factorial requires a non-negative integer.")

        return math.factorial(int(num))

    if choice == "14":
        return math.pi

    if choice == "15":
        return math.e

    return None


def main():
    """Run the scientific calculator application."""

    print("Welcome to Scientific Calculator!")

    while True:
        display_menu()

        choice = input("\nChoose an option (1-16): ")

        if choice == "16":
            print("\nThank you for using Scientific Calculator!")
            break

        if choice not in {str(i) for i in range(1, 16)}:
            print("Invalid menu selection.")
            continue

        try:
            result = calculate(choice)

            print("\n========== RESULT ==========")
            print(result)

        except (ValueError, ZeroDivisionError) as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()