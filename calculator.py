"""A simple calculator that accepts numbers and an operator from the user."""


def get_number(prompt):
    """Keep asking until the user enters a number."""
    # Repeat the prompt until a valid number is entered.
    while True:
        # Remove extra spaces before trying to convert the user's answer.
        number_text = input(prompt).strip()

        try:
            # Convert the text to a number so it can be used in a calculation.
            return float(number_text)
        except ValueError:
            # Explain the problem and let the loop ask for another answer.
            print("Please enter a valid number, such as 5 or 2.5.")


def calculator(num1, num2):
    """Ask for an operator and return the calculation or an error message."""
    # Ask which calculation the user wants to perform.
    operator = input("Enter an operator (+, -, *, /): ").strip()

    # Add the two numbers when the user enters the plus operator.
    if operator == "+":
        return num1 + num2
    # Subtract the second number from the first for the minus operator.
    elif operator == "-":
        return num1 - num2
    # Multiply the numbers when the user enters the multiplication operator.
    elif operator == "*":
        return num1 * num2
    # Divide the first number by the second for the division operator.
    elif operator == "/":
        # Check for zero first because division by zero is not allowed.
        if num2 == 0:
            return "Cannot divide by zero. Please try a different second number."

        return num1 / num2
    # Explain which operators are accepted if the user's choice is not valid.
    else:
        return f"Invalid operator '{operator}'. Please choose +, -, *, or /."


def main():
    """Run calculator rounds until the user chooses to stop."""
    # Welcome the user before starting the first calculation.
    print("Welcome to the Simple Calculator!")

    # Keep running calculation rounds until the user chooses to quit.
    while True:
        # Ask for both numbers, retrying automatically if either is not valid.
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")

        # Call the calculator, which asks the user to choose an operator.
        result = calculator(num1, num2)

        # Convert whole-number floats to integers so they display without .0.
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        # Show either the numeric answer or the friendly error message.
        print(f"Result: {result}")

        # Remove spaces and ignore letter case in the user's continue answer.
        continue_answer = input("Would you like to calculate again? (yes/no): ").strip().lower()

        # Start another round only when the user answers yes or y.
        if continue_answer not in ("yes", "y"):
            # Say goodbye before leaving the loop.
            print("Thanks for using the Simple Calculator. Goodbye!")
            break


# Run the program only when this file is started directly.
if __name__ == "__main__":
    main()