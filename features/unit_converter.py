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

        choice = input("Choose a conversion (1-7): ").strip()

        if choice == "7":
            print("Returning to the main menu...")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice. Please select 1 to 7.")
            continue

        try:
            value = float(input("Enter the value to convert: "))

            if choice == "1":
                print(value, "kilometers =", round(value * 1000, 2), "meters")
            elif choice == "2":
                print(value, "meters =", round(value / 1000, 2), "kilometers")
            elif choice == "3":
                print(value, "kilograms =", round(value * 1000, 2), "grams")
            elif choice == "4":
                print(value, "grams =", round(value / 1000, 2), "kilograms")
            elif choice == "5":
                print(value, "Celsius =", round((value * 9 / 5) + 32, 2), "Fahrenheit")
            elif choice == "6":
                print(value, "Fahrenheit =", round((value - 32) * 5 / 9, 2), "Celsius")

        except ValueError:
            print("Invalid input. Please enter a number.")



