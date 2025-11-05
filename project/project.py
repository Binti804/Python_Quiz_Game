def load_questions():
    """
    Returns a list of dictionaries.
    Each dictionary represents one multiple-choice question.
    """
    questions = [
        {
            "question": "What keyword is used to define a function in Python?",
            "options": ["func", "define", "def", "function"],
            "answer": "def"
        },
        {
            "question": "What is the output of print(2 ** 3)?",
            "options": ["6", "8", "9", "23"],
            "answer": "8"
        },
        {
            "question": "Which of the following is a Python data type?",
            "options": ["integer", "string", "boolean", "all of the above"],
            "answer": "all of the above"
        }
    ]
    return questions


def ask_question(q):
    """
    Displays one question, asks for user input, and returns True if correct, else False.
    """
    print("\n" + q["question"])
    for i, option in enumerate(q["options"], start=1):
        print(f"{i}. {option}")
    answer = input("Your answer (1-4): ")

    # Validate input
    if not answer.isdigit() or int(answer) not in range(1, 5):
        print("Invalid input. Please enter a number from 1 to 4.")
        return False

    # Check if correct
    chosen = q["options"][int(answer) - 1]
    if chosen.lower() == q["answer"].lower():
        print("✅ Correct!")
        return True
    else:
        print(f"❌ Wrong! The correct answer is '{q['answer']}'.")
        return False


def calculate_score(results):
    """
    Takes a list of True/False values representing correct answers.
    Returns the total score as an integer.
    """
    return sum(1 for result in results if result)


def main():
    print("🎮 Welcome to the Python Quiz!")
    questions = load_questions()
    results = []

    for q in questions:
        correct = ask_question(q)
        results.append(correct)

    score = calculate_score(results)
    print(f"\n🏁 Your final score: {score} / {len(questions)}")


if __name__ == "__main__":
    main()
