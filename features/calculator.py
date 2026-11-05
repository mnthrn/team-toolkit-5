def calculator():
    while True:
        print("\n===== SIMPLE CALCULATOR =====")
        print("Type 'back' to return to the main menu.")

        first = input("Enter the first number: ").strip()
        if first.lower() == "back":
            print("Returning to the main menu...")
            break

        try:
            num1 = float(first)
            operator = input("Enter an operator (+, -, *, /): ").strip()
            num2 = float(input("Enter the second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Cannot divide by zero.")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator.")
                continue

            print("Result:", result)

        except ValueError:
            print("Invalid input. Please enter numbers only.")



