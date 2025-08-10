def get_number(prompt):
    """Prompt the user until a valid float is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_operator(prompt):
    """Prompt the user until a valid operator is entered."""
    valid_ops = ('+', '-', '*', '/')
    while True:
        op = input(prompt).strip()
        if op in valid_ops:
            return op
        print(f"Invalid operator. Please choose from {valid_ops}.")

def calculate(num1, num2, operator):
    """Perform the calculation based on the operator."""
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2

def main():
    print("Welcome to Python Calculator")
    while True:
        num1 = get_number("Enter the first number: ")
        op = get_operator("Enter operator (+, -, *, /): ")
        num2 = get_number("Enter the second number: ")

        result = calculate(num1, num2, op)
        print(f"Result: {result}")

        again = input("Do you want another calculation? (y/n): ").strip().lower()
        if again != 'y':
            print("Thank you for using the calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
