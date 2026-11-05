def calculate_gpa():
    print("\n===== GPA Calculator =====")

    try:
        subjects = int(input("Enter number of subjects: "))

        if subjects <= 0:
            print("Error: Number of subjects must be positive.")
            return

        total_grade_points = 0

        for i in range(subjects):
            print("\nSubject", i + 1)

            while True:
                grade = float(input("Enter grade point (0.00 - 4.00): "))

                if 0 <= grade <= 4:
                    break
                print("Invalid grade point! Enter between 0 and 4.")

            total_grade_points += grade

        gpa = total_grade_points / subjects

        print("\n===== Result =====")
        print("Total Subjects:", subjects)
        print("Your GPA:", round(gpa, 2))

    except ValueError:
        print("Invalid input! Please enter numbers only.")



