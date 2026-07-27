"""
Week 1 Project: Quiz Engine (reference solution)
"""

quiz = [
    {
        "question": "What does print() do in Python?",
        "choices": ["Deletes a variable", "Displays output to the screen", "Creates a loop"],
        "answer": 2,
    },
    {
        "question": "Which of these is a Python data type?",
        "choices": ["dict", "form", "table"],
        "answer": 1,
    },
    {
        "question": "What keyword starts a loop that repeats a fixed number of times over a list?",
        "choices": ["while", "for", "if"],
        "answer": 2,
    },
    {
        "question": "Which block catches an error instead of crashing the program?",
        "choices": ["try/except", "if/else", "def/return"],
        "answer": 1,
    },
    {
        "question": "What does a function's `return` statement do?",
        "choices": ["Prints a value to the screen", "Deletes the function", "Sends a value back to the caller"],
        "answer": 3,
    },
]


def ask_question(question_data):
    print(f"\n{question_data['question']}")
    for i, choice in enumerate(question_data["choices"], start=1):
        print(f"  {i}. {choice}")

    try:
        user_answer = int(input(f"Your answer (1-{len(question_data['choices'])}): "))
    except ValueError:
        print("That's not a valid number — counting this one as incorrect.")
        return False

    return user_answer == question_data["answer"]


def run_quiz(questions):
    score = 0
    for i, question_data in enumerate(questions, start=1):
        print(f"Question {i}:", end=" ")
        correct = ask_question(question_data)
        if correct:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")
    return score


def show_result(score, total):
    print(f"\nYou scored {score}/{total}.")
    if score == total:
        print("Perfect score! Week 1 fundamentals: locked in.")
    elif score >= total / 2:
        print("Nice work — you've got Week 1's fundamentals down.")
    else:
        print("Keep practicing Days 1-4 before moving to Week 2.")


if __name__ == "__main__":
    final_score = run_quiz(quiz)
    show_result(final_score, len(quiz))
