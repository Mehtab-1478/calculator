"""A simple command-line calculator."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus by zero.")
    return a % b


OPERATIONS = {
    "1": ("Addition (+)", add),
    "2": ("Subtraction (-)", subtract),
    "3": ("Multiplication (*)", multiply),
    "4": ("Division (/)", divide),
    "5": ("Power (^)", power),
    "6": ("Modulus (%)", modulus),
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


def format_result(value):
    """Show whole numbers without a trailing .0"""
    return int(value) if value == int(value) else round(value, 10)


def show_menu():
    print("\n===== PYTHON CALCULATOR =====")
    for key, (name, _) in OPERATIONS.items():
        print(f"  {key}. {name}")
    print("  0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an operation: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("Invalid choice. Please try again.")
            continue

        name, func = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result = func(a, b)
            print(f"Result: {format_result(result)}")
        except (ZeroDivisionError, OverflowError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()