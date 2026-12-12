def run_calculators():
    print("Simple Calculator")
    print("Operations: +, -, *, /")

    while True:
        try:
            num1 = float(input("Enter first number: "))
            operation = input("Enter operation (+, -, *, /): ").strip()
            num2 = float(input("Enter second number: "))

            if operation == "+":
                result = num1 + num2
            elif operation == "-":
                result = num1 - num2
            elif operation == "*":
                result = num1 * num2
            elif operation == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                else:
                    result = num1 / num2
            else:
                print("Error: Invalid operation.")
                result = None

            if operation == "/" and num2 == 0:
                result = None

            if result is not None:
                print(f"Result: {result}")
        except ValueError:
            print("Error: Please enter a valid number.")

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            break


if __name__ == "__main__":
    run_calculator()