test_cases = [
    {
        "topic": "General Knowledge",
        "question": "What is the capital of Japan?",
        "expected": "Tokyo",
        "model_a": "Tokyo",
        "model_b": "Tokyo"
    },
    {
        "topic": "General Knowledge",
        "question": "What is the chemical formula for water?",
        "expected": "H2O",
        "model_a": "H2O",
        "model_b": "H2O"
    },
    {
        "topic": "General Knowledge",
        "question": "Which planet is known as the Red Planet?",
        "expected": "Mars",
        "model_a": "Venus",
        "model_b": "Mars"
    },
    {
        "topic": "Math",
        "question": "What is 7 x 8?",
        "expected": "56",
        "model_a": "56",
        "model_b": "54"
    },
    {
        "topic": "Math",
        "question": "What is 15 + 9?",
        "expected": "24",
        "model_a": "24",
        "model_b": "25"
    },
    {
        "topic": "Math",
        "question": "What is 20 - 7?",
        "expected": "13",
        "model_a": "13",
        "model_b": "13"
    },
    {
        "topic": "Following Instructions",
        "question": "Answer with one word only: Name a primary color.",
        "expected": "Red",
        "model_a": "Red",
        "model_b": "Red"
    },
    {
        "topic": "Following Instructions",
        "question": "Reply with only the number of hours in a day.",
        "expected": "24",
        "model_a": "A day has 24 hours",
        "model_b": "24"
    }
]


def check_answer(expected, actual):
    """Compare two answers without case or outside-space differences."""
    expected = expected.strip().lower()
    actual = actual.strip().lower()
    return expected == actual


def show_test_cases(test_cases):
    """Print the questions and their expected answers."""
    print("\nSaved test questions")
    print("--------------------")

    for number, case in enumerate(test_cases, start=1):
        print(f"{number}. [{case['topic']}] {case['question']}")
        print(f"   Expected answer: {case['expected']}")


def show_scoring_rules():
    """Explain how ModelBench checks answers and scores each model."""
    print("\nScoring rules")
    print("-------------")
    print("Answers are compared after trimming outside spaces and using lowercase.")
    print("Accuracy = correct answers / total questions * 100")
    print("This program uses saved sample answers. It does not call live AI models.")


def run_evaluation(test_cases):
    """Compare both models' saved answers with the expected answers."""
    model_a_correct = 0
    model_b_correct = 0
    model_a_mistakes = []
    model_b_mistakes = []

    for case in test_cases:
        if check_answer(case["expected"], case["model_a"]):
            model_a_correct += 1
        else:
            mistake = f"{case['question']} | Expected: {case['expected']} | Got: {case['model_a']}"
            model_a_mistakes.append(mistake)

        if check_answer(case["expected"], case["model_b"]):
            model_b_correct += 1
        else:
            mistake = f"{case['question']} | Expected: {case['expected']} | Got: {case['model_b']}"
            model_b_mistakes.append(mistake)

    total_questions = len(test_cases)
    model_a_accuracy = model_a_correct / total_questions * 100
    model_b_accuracy = model_b_correct / total_questions * 100

    print("\nModelBench results")
    print("------------------")
    print(f"Model A: {model_a_correct} of {total_questions} correct ({model_a_accuracy}%)")
    print(f"Model B: {model_b_correct} of {total_questions} correct ({model_b_accuracy}%)")

    if model_a_correct > model_b_correct:
        print("Model A scored higher on these questions.")
    elif model_b_correct > model_a_correct:
        print("Model B scored higher on these questions.")
    else:
        print("The models tied on these questions.")

    print("\nModel A mistakes:")
    if model_a_mistakes:
        for mistake in model_a_mistakes:
            print(f"- {mistake}")
    else:
        print("- None")

    print("\nModel B mistakes:")
    if model_b_mistakes:
        for mistake in model_b_mistakes:
            print(f"- {mistake}")
    else:
        print("- None")

    print("\nThese results describe only the eight saved examples.")


def main():
    """Show the menu and run the selected action."""
    while True:
        print("\n=== ModelBench: AI Evaluation Lab ===")
        print("1. Run the evaluation")
        print("2. Show the saved questions")
        print("3. Explain the scoring")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_evaluation(test_cases)
        elif choice == "2":
            show_test_cases(test_cases)
        elif choice == "3":
            show_scoring_rules()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")

main()
