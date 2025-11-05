import pytest
from project import load_questions, ask_question, calculate_score

def test_load_questions():
    questions = load_questions()
    # Ensure it returns a list
    assert isinstance(questions, list)
    # Ensure each item is a dictionary
    assert all(isinstance(q, dict) for q in questions)
    # Ensure each question has the required keys
    for q in questions:
        assert "question" in q
        assert "options" in q
        assert "answer" in q


def test_calculate_score():
    # Example: 3 correct, 2 wrong
    results = [True, False, True, True, False]
    assert calculate_score(results) == 3

    # All correct
    assert calculate_score([True, True, True]) == 3

    # All wrong
    assert calculate_score([False, False]) == 0

    # Empty list
    assert calculate_score([]) == 0


def test_ask_question(monkeypatch):
    # Simulate correct answer
    q = {
        "question": "What keyword defines a function?",
        "options": ["func", "define", "def", "lambda"],
        "answer": "def"
    }
    # Monkeypatch user input to simulate user typing "3"
    monkeypatch.setattr("builtins.input", lambda _: "3")
    result = ask_question(q)
    assert result is True

    # Simulate incorrect answer
    monkeypatch.setattr("builtins.input", lambda _: "1")
    result = ask_question(q)
    assert result is False

    # Simulate invalid input
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    result = ask_question(q)
    assert result is False
