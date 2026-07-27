"""
Week 1 Project: Quiz Engine (starter)

Build this up piece by piece. Run it often with:
    python starter.py
"""

quiz = [
    {
        "question": "What does print() do in Python?",
        "choices": ["Deletes a variable", "Displays output to the screen", "Creates a loop"],
        "answer": 2,  # index of the correct choice (1-based, matching what's shown to the user)
    },
    {
        "question": "Which of these is a Python data type?",
        "choices": ["dict", "form", "table"],
        "answer": 1,
    },
    # TODO: add at least 3 more questions
]


def ask_question(question_data):
    """
    Show one question and its choices, get the user's answer,
    and return True if correct, False otherwise.

    TODO:
      - print question_data["question"]
      - loop over question_data["choices"] and print each one numbered (1, 2, 3...)
      - use input() to get the user's answer
      - wrap the int(...) conversion in try/except in case they type something invalid
      - compare their answer to question_data["answer"] and return True/False
    """
    pass  # replace with your implementation


def run_quiz(questions):
    """
    Loop over all questions, track the score, and return the final score.

    TODO:
      - start a score counter at 0
      - loop over `questions`, calling ask_question() for each
      - print "Correct!" or "Incorrect." after each one
      - increase the score counter when correct
      - return the final score
    """
    pass  # replace with your implementation


def show_result(score, total):
    """
    Print a final message based on performance.

    TODO:
      - print "You scored {score}/{total}."
      - add an if/elif/else for an encouraging message based on the score
        (e.g. score == total -> "Perfect score!", score >= total/2 -> "Nice work!",
        else -> "Keep practicing!")
    """
    pass  # replace with your implementation


if __name__ == "__main__":
    final_score = run_quiz(quiz)
    show_result(final_score, len(quiz))
