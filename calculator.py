import math

# ADVANCED SCIENTIFIC CALCULATOR

def show_menu():
    print("\n" + "=" * 45)
    print("       ADVANCED SCIENTIFIC CALCULATOR")
    print("=" * 45)

    print("\n--- BASIC OPERATIONS ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Floor Division (//)")

    print("\n--- ADVANCED OPERATIONS ---")
    print("7. Power (x^y)")
    print("8. Square Root")
    print("9. Cube Root")
    print("10. Percentage")
    print("11. Factorial")
    print("12. Absolute Value")

    print("\n--- SCIENTIFIC OPERATIONS ---")
    print("13. Sine (sin)")
    print("14. Cosine (cos)")
    print("15. Tangent (tan)")
    print("16. Logarithm (log10)")
    print("17. Natural Logarithm (ln)")
    print("18. Exponential (e^x)")

    print("\n--- OTHER OPERATIONS ---")
    print("19. Average of Two Numbers")
    print("20. Round a Number")
    print("21. Reciprocal (1/x)")
    print("22. Pi Value")

    print("\n0. Exit")
    print("=" * 45)


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    while True:
        show_menu()

        choice = input("\nEnter your choice (0-22): ")

        if choice == "0":
            print("\nThank you for using the calculator!")
            break

        if choice == "22":
            print("Pi Value:", math.pi)
            continue

        if choice in ["1", "2", "3", "4", "5", "6",
                      "7", "19"]:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            if choice == "1":
                print("Result:", num1 + num2)

            elif choice == "2":
                print("Result:", num1 - num2)

            elif choice == "3":
                print("Result:", num1 * num2)

            elif choice == "4":
                if num2 != 0:
                    print("Result:", num1 / num2)
                else:
                    print("Error: Cannot divide by zero!")

            elif choice == "5":
                if num2 != 0:
                    print("Result:", num1 % num2)
                else:
                    print("Error: Cannot divide by zero!")

            elif choice == "6":
                if num2 != 0:
                    print("Result:", num1 // num2)
                else:
                    print("Error: Cannot divide by zero!")

            elif choice == "7":
                try:
                    print("Result:", num1 ** num2)
                except OverflowError:
                    print("Error: Result is too large!")

            elif choice == "19":
                print("Average:", (num1 + num2) / 2)

        elif choice in ["8", "9", "10", "11", "12",
                        "13", "14", "15", "16", "17",
                        "18", "20", "21"]:

            num = get_number("Enter a number: ")

            if choice == "8":
                if num >= 0:
                    print("Square Root:", math.sqrt(num))
                else:
                    print("Error: Negative number!")

            elif choice == "9":
                result = math.copysign(abs(num) ** (1 / 3), num)
                print("Cube Root:", result)

            elif choice == "10":
                percentage = get_number("Enter percentage: ")
                print("Percentage Result:", num * percentage / 100)

            elif choice == "11":
                if num >= 0 and num.is_integer():
                    print("Factorial:", math.factorial(int(num)))
                else:
                    print("Error: Enter a non-negative integer!")

            elif choice == "12":
                print("Absolute Value:", abs(num))

            elif choice == "13":
                print("Sine:", math.sin(math.radians(num)))

            elif choice == "14":
                print("Cosine:", math.cos(math.radians(num)))

            elif choice == "15":
                if num % 180 == 90:
                    print("Error: Tangent is undefined!")
                else:
                    print("Tangent:", math.tan(math.radians(num)))

            elif choice == "16":
                if num > 0:
                    print("Logarithm:", math.log10(num))
                else:
                    print("Error: Enter a positive number!")

            elif choice == "17":
                if num > 0:
                    print("Natural Log:", math.log(num))
                else:
                    print("Error: Enter a positive number!")

            elif choice == "18":
                try:
                    print("Exponential:", math.exp(num))
                except OverflowError:
                    print("Error: Number is too large!")

            elif choice == "20":
                digits = get_number("Decimal places: ")
                if digits >= 0 and digits.is_integer():
                    print("Rounded Result:", round(num, int(digits)))
                else:
                    print("Error: Enter a non-negative integer!")

            elif choice == "21":
                if num != 0:
                    print("Reciprocal:", 1 / num)
                else:
                    print("Error: Zero has no reciprocal!")

        else:
            print("Invalid choice! Select a number from 0 to 22.")


if __name__ == "__main__":
    calculator()