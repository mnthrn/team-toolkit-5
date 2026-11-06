from features.calculator import calculator
from features.unit_converter import unit_converter
from features.gpa_calculator import calculate_gpa
from features.quiz import start_quiz
from features.todo_list import todo_list
from features.simple_interest import simple_interest


def main():
    while True:
        print("\n===== TEAM TOOLKIT =====")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. GPA Calculator")
        print("4. Quiz")
        print("5. To-Do List")
        print("6. Simple Interest Calculator")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            calculate_gpa()
        elif choice == "4":
            start_quiz()
        elif choice == "5":
            todo_list()
        elif choice == "6":
            simple_interest()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 7.")


if __name__ == "__main__":
    main()