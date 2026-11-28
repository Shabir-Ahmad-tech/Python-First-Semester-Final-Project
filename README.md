# ModelBench: AI Evaluation Lab

ModelBench is a small, menu-driven Python project that compares two sets of saved sample answers against expected answers. It demonstrates how to organize test data, normalize strings, count correct answers, calculate accuracy, and report mistakes.

> **Scope:** ModelBench does not call, train, or benchmark live AI models. “Model A” and “Model B” are sample answers stored in the project file. The results describe these eight examples only.

## What it does

From the terminal menu, you can:

1. Run the evaluation for both answer sets.
2. View the eight saved questions and expected answers.
3. Read the scoring rules.
4. Exit the program.

The questions cover general knowledge, math, and following instructions. When an answer is wrong, ModelBench reports the question, expected answer, and saved answer for that model.

## Scoring

Before comparing two answers, `check_answer()` removes leading and trailing whitespace and converts both strings to lowercase. It then checks for an exact match.

```text
Accuracy = correct answers / total questions × 100
```

For example, `"  TOKYO  "` matches `"Tokyo"` after normalization. However, `"A day has 24 hours"` does not match the expected answer `"24"`; ModelBench does not interpret meaning or accept equivalent wording.

## Current sample results

With the answers currently saved in `test_cases`, both answer sets score **6 out of 8 (75%)**.

- **Model A** misses the Red Planet question and the instruction to reply with only the number of hours in a day.
- **Model B** misses `7 × 8` and `15 + 9`.

The overall scores tie, but the answer sets miss different questions. These scores apply only to the supplied examples; they are not a general measure of AI quality.

## Requirements

- Python 3
- No external packages
- A terminal or command prompt

## Run the program

Open a terminal in the project folder and run:

```bash
python project.py
```

On some systems, the command may be:

```bash
python3 project.py
```

Choose an option by entering `1`, `2`, `3`, or `4` at the prompt. After an action, the menu appears again until you choose **4. Exit**.

## How the code is organized

- `test_cases` stores eight dictionaries. Each record includes a topic, question, expected answer, and saved answers for both models.
- `check_answer(expected, actual)` normalizes and compares two strings.
- `show_test_cases(test_cases)` prints the saved questions and expected answers.
- `show_scoring_rules()` explains the matching rule.
- `run_evaluation(test_cases)` counts correct answers, calculates accuracy, and prints each model’s mistakes.
- `main()` displays the menu and routes the selected option to the appropriate function.

## Team

- Shabir Ahmad
- Hassan Ali
- Karki Supan
- Mim Aiman Jahan

## Learning goals

This project provides practice with Python lists and dictionaries, functions, loops, conditionals, user input, string methods, counters, formatted output, and simple accuracy calculations.
