def get_questions():
    return [
        {
            "question": "What is the capital of France?",
            "choices": ["A) Paris", "B) London", "C) Rome", "D) Berlin"],
            "answer": "A"
        },
        {
            "question": "Which language is primarily used for web page structure?",
            "choices": ["A) Python", "B) HTML", "C) Java", "D) C++"],
            "answer": "B"
        },
        {
            "question": "What is 7 + 5?",
            "choices": ["A) 10", "B) 11", "C) 12", "D) 13"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "choices": ["A) Mars", "B) Venus", "C) Jupiter", "D) Saturn"],
            "answer": "A"
        },
        {
            "question": "Which Python keyword is used to create a function?",
            "choices": ["A) define", "B) func", "C) def", "D) fun"],
            "answer": "C"
        }
    ]

def show_solution(questions):
    print("\nSolution Key:")
    for index, item in enumerate(questions, start=1):
        print(f"{index}. {item['question']}")
        print(f"   Correct answer: {item['answer']}\n")

def run_quiz():
    questions = get_questions()
    print("Welcome to the quiz!")
    print("Type the letter for each answer.")
    print("Type 'solve' to show the answers now.")
    print("Type 'quit' to stop early.\n")

    score = 0
    answers = []

    for index, item in enumerate(questions, start=1):
        print(f"Question {index}: {item['question']}")
        for choice in item["choices"]:
            print(choice)

        user_input = input("Your answer: ").strip().upper()

        if user_input == "QUIT":
            print("\nQuiz exited early.")
            break

        if user_input == "SOLVE":
            show_solution(questions)
            return

        if user_input == item["answer"]:
            print("Correct!\n")
            score += 1
            answers.append((item["question"], user_input, True, item["answer"]))
        else:
            print(f"Incorrect. The correct answer is {item['answer']}.\n")
            answers.append((item["question"], user_input, False, item["answer"]))

    print("Quiz complete!\n")
    print(f"Score: {score} out of {len(questions)}")
    print(f"Percentage: {score / len(questions) * 100:.1f}%\n")

    print("Review:")
    for question, given, correct, answer in answers:
        status = "Correct" if correct else "Wrong"
        print(f"- {question}")
        print(f"  Your answer: {given} ({status}) | Correct: {answer}\n")

if __name__ == "__main__":
    run_quiz()