def add_numbers(a, b):
    return a + b

def subtract_numbers(a, b):
    return a - b

def multiply_numbers(a, b):
    return a * b

def divide_numbers(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def get_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")


def main():
    num1 = get_input("Enter the first number: ")
    num2 = get_input("Enter the second number: ")

    add = add_numbers(num1, num2)
    print(f"Addition: {add}")

    sub = subtract_numbers(num1, num2)
    print(f"Subtraction: {sub}")

    mul = multiply_numbers(num1, num2)
    print(f"Multiplication: {mul}")

    try:
        div = divide_numbers(num1, num2)
        print(f"Division: {div}")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()