def unit_converter():
    while True:
        print("\n===== UNIT CONVERTER =====")
        print("1. Kilometers to Meters")
        print("2. Meters to Kilometers")
        print("3. Kilograms to Grams")
        print("4. Grams to Kilograms")
        print("5. Celsius to Fahrenheit")
        print("6. Fahrenheit to Celsius")
        print("7. Back to Main Menu")

        choice = input("Choose a conversion (1-7): ")

        if choice == "7":
            print("Returning to the main menu...")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice. Please select 1 to 7.")
            continue

        try:
            value = float(input("Enter the value to convert: "))

            if choice == "1":
                result = value * 1000
                print(value, "kilometers =", result, "meters")

            elif choice == "2":
                result = value / 1000
                print(value, "meters =", result, "kilometers")

            elif choice == "3":
                result = value * 1000
                print(value, "kilograms =", result, "grams")

            elif choice == "4":
                result = value / 1000
                print(value, "grams =", result, "kilograms")

            elif choice == "5":
                result = (value * 9 / 5) + 32
                print(value, "Celsius =", result, "Fahrenheit")

            elif choice == "6":
                result = (value - 32) * 5 / 9
                print(value, "Fahrenheit =", result, "Celsius")

        except ValueError:
            print("Invalid input. Please enter a number.")

