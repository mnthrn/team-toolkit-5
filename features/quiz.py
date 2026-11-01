def start_quiz():
    print("===== Welcome to Quiz Game =====")

    questions = [
        {
            "question": "1. Which language is used for web development?",
            "options": ["A. Python", "B. HTML", "C. C", "D. Java"],
            "answer": "B"
        },
        {
            "question": "2. What does CPU stand for?",
            "options": [
                "A. Central Processing Unit",
                "B. Computer Personal Unit",
                "C. Central Program Unit",
                "D. Control Processing User"
            ],
            "answer": "A"
        },
        {
            "question": "3. Which one is an operating system?",
            "options": ["A. Python", "B. Windows", "C. HTML", "D. MySQL"],
            "answer": "B"
        },
        {
            "question": "4. What is the extension of a Python file?",
            "options": [ "A. .java", "B. .html", "C. .py", "D. .cpp"],
            "answer": "C"
        },
        {
            "question": "5. Which device is used to input data?",
            "options": ["A. Monitor", "B. Printer", "C. Speaker", "D. Keyboard"],
            "answer": "D"
        }
    ]

    score = 0

    for q in questions:
        print("\n" + q["question"])

        for option in q["options"]:
            print(option)

        while True:
            user_answer = input("Enter your answer (A/B/C/D): ").upper().strip()

            if user_answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid input! Please enter A, B, C, or D.")

        if user_answer == q["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", q["answer"])

    print("\n===== Quiz Result =====")
    print("Total Questions:", len(questions))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(questions) - score)
    print("Your Score:", score, "/", len(questions))

    print("Thank you for playing!")


start_quiz()

