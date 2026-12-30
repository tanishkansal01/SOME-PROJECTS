"""Interactive CLI trivia quiz game."""

from __future__ import annotations

QUESTIONS: list[dict[str, object]] = [
    {
        "question": "Which keyword defines a function in Python?",
        "options": ["func", "def", "function", "lambda"],
        "answer": 2,
    },
    {
        "question": "Which HTTP status code means 'Not Found'?",
        "options": ["200", "301", "403", "404"],
        "answer": 4,
    },
    {
        "question": "What data structure follows LIFO order?",
        "options": ["Queue", "Stack", "Heap", "Graph"],
        "answer": 2,
    },
    {
        "question": "Which git command creates and switches to a new branch?",
        "options": ["git checkout -b", "git merge", "git stash", "git tag"],
        "answer": 1,
    },
    {
        "question": "What is the time complexity of binary search on a sorted list?",
        "options": ["O(n)", "O(n log n)", "O(log n)", "O(1)"],
        "answer": 3,
    },
]


def score_quiz(questions: list[dict[str, object]], answers: list[int]) -> tuple[int, int]:
    """Return (correct_count, total_count) for submitted 1-indexed answers."""
    correct = sum(1 for q, ans in zip(questions, answers) if ans == q["answer"])
    return correct, len(questions)


def play() -> None:
    print("Python & CS Trivia Quiz\n")
    submitted: list[int] = []
    for idx, item in enumerate(QUESTIONS, start=1):
        print(f"Q{idx}. {item['question']}")
        for opt_idx, opt in enumerate(item["options"], start=1):
            print(f"  {opt_idx}) {opt}")
        while True:
            raw = input("Your answer (1-4): ").strip()
            if raw in {"1", "2", "3", "4"}:
                choice = int(raw)
                submitted.append(choice)
                if choice == item["answer"]:
                    print("Correct!\n")
                else:
                    print(f"Wrong. Correct option: {item['answer']}\n")
                break
            print("Please enter 1, 2, 3, or 4.")

    correct, total = score_quiz(QUESTIONS, submitted)
    print(f"Final Score: {correct}/{total}")


if __name__ == "__main__":
    play()
