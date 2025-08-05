def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero."
    return x / y

def calculator():
    print("=== Simple Python Calculator ===")
    print("Operations:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    while True:
        try:
            choice = input("\nSelect operation (+, -, *, / or 'q' to quit): ").strip()
            if choice.lower() == 'q':
                print("Exiting calculator. Goodbye!")
                break

            if choice not in ['+', '-', '*', '/']:
                print("Invalid input. Please select a valid operation.")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '+':
                result = add(num1, num2)
            elif choice == '-':
                result = subtract(num1, num2)
            elif choice == '*':
                result = multiply(num1, num2)
            elif choice == '/':
                result = divide(num1, num2)

            print(f"Result: {result}")
        except ValueError:
            print("Invalid number. Please try again.")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    calculator()
