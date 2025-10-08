class Calculator:
    def add(self, a, b):
        self._validate_numbers(a, b)
        return a + b

    def subtract(self, a, b):
        self._validate_numbers(a, b)
        return a - b

    def multiply(self, a, b):
        self._validate_numbers(a, b)
        return a * b

    def divide(self, a, b):
        self._validate_numbers(a, b)
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def _validate_numbers(self, a, b):
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")


def main():
    calc = Calculator()

    while True:
        print("\nSimple Calculator")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        try:
            choice = input("Choose an operation (1-5): ")

            if choice == '5':
                print("Goodbye!")
                break

            if choice not in ['1', '2', '3', '4']:
                print("Invalid choice. Please select 1-5.")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                result = calc.add(num1, num2)
                print(f"{num1} + {num2} = {result}")
            elif choice == '2':
                result = calc.subtract(num1, num2)
                print(f"{num1} - {num2} = {result}")
            elif choice == '3':
                result = calc.multiply(num1, num2)
                print(f"{num1} * {num2} = {result}")
            elif choice == '4':
                result = calc.divide(num1, num2)
                print(f"{num1} / {num2} = {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except TypeError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()