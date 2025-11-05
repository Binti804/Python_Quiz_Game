# Python Quiz Game
#### Video Demo: <[URL HERE](https://youtu.be/rx9w0KhcVeM)>
#### Description:
The Python Quiz Game is a simple terminal-based quiz program written in Python.

The game welcomes the player and presents multiple-choice questions about Python programming. Each question has four options, and the player selects an answer by entering the number (1–4) corresponding to their choice. The program checks whether the answer is correct, provides feedback, and tracks the total score. At the end of the quiz, the final score is displayed.

### Features
- Three multiple-choice questions about Python.
- Input validation for correct option numbers.
- Instant feedback (Correct/Wrong) for each answer.
- A final scoreboard at the end of the quiz.
- Simple and clear structure — ideal for learning function-based Python design.

### File Descriptions
- **project.py** – Contains the main game logic, including:
  - `load_questions()` → Loads a list of question dictionaries.
  - `ask_question()` → Displays a question and handles user input.
  - `calculate_score()` → Calculates the final score based on correct answers.
  - `main()` → Runs the entire quiz sequence.
- **test_project.py** – Contains automated tests using `pytest` for all three functions.
- **requirements.txt** – Lists required dependencies (`pytest`).

### Design Choices
- The quiz questions are stored in a list of dictionaries for simplicity and easy modification.
- Each function is small, focused, and testable.
- The game logic avoids external files or databases to keep the project lightweight and easy to run.
- The tests use Python’s `monkeypatch` to simulate user input for `ask_question()`.

### How to Run
1. Ensure Python and pytest are installed.
2. Run the quiz:

"python project.py"

### To test functions
"pytest"

### Author Information
Author: Ishrat Jahan Binti
GitHub Username: bantush
edX Username:  IB_2510_QP4W
Location: Dhaka, Bangladesh

