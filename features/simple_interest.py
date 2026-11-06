def simple_interest():
    print("\n===== SIMPLE INTEREST CALCULATOR =====")

    try:
        principal = float(input("Enter the principal amount: "))
        rate = float(input("Enter the annual interest rate (%): "))
        time = float(input("Enter the time period (in years): "))

        if principal < 0 or rate < 0 or time < 0:
            print("Error: Values cannot be negative.")
            return

        interest = (principal * rate * time) / 100
        total_amount = principal + interest

        print("\n===== Result =====")
        print("Principal Amount:", principal)
        print("Simple Interest:", round(interest, 2))
        print("Total Amount:", round(total_amount, 2))

    except ValueError:
        print("Invalid input. Please enter numbers only.")