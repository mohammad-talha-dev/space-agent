"""Quiz logic for Space Fractions.

This module has no Tkinter code so it can be tested without a display.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass(frozen=True)
class Question:
    """A single multiple-choice fraction question."""

    prompt: str
    choices: List[str]
    correct_index: int

    def __post_init__(self) -> None:
        if not self.choices:
            raise ValueError("Question must have at least one choice.")
        if not 0 <= self.correct_index < len(self.choices):
            raise ValueError("correct_index must point to a choice.")


class FractionQuiz:
    """Tracks the current question, score, and finished state."""

    def __init__(self, questions: Optional[List[Question]] = None) -> None:
        self.questions: List[Question] = (
            list(questions) if questions is not None else create_default_questions()
        )
        if not self.questions:
            raise ValueError("Question list cannot be empty.")
        self.current_index = 0
        self.score = 0
        self.finished = False

    @property
    def total_questions(self) -> int:
        return len(self.questions)

    @property
    def question_number(self) -> int:
        return self.current_index + 1

    @property
    def current_question(self) -> Question:
        if self.finished:
            raise ValueError("Quiz is already finished.")
        return self.questions[self.current_index]

    def answer(self, choice_index: int) -> bool:
        """Submit an answer for the current question and advance the quiz.

        Returns True when the answer is correct.
        """
        if self.finished:
            raise ValueError("Quiz is already finished.")

        question = self.current_question
        if not 0 <= choice_index < len(question.choices):
            raise ValueError("choice_index is out of range.")

        is_correct = choice_index == question.correct_index
        if is_correct:
            self.score += 1

        self.current_index += 1
        if self.current_index >= len(self.questions):
            self.finished = True

        return is_correct

    def restart(self) -> None:
        """Reset the quiz so it can be played again."""
        self.current_index = 0
        self.score = 0
        self.finished = False


def create_default_questions() -> List[Question]:
    """Return a small set of sixth-grade fraction questions."""
    return [
        Question(
            "What is 1/2 + 1/3?",
            ["1/5", "2/5", "5/6", "2/6"],
            2,
        ),
        Question(
            "What is 3/4 - 1/8?",
            ["5/8", "2/4", "7/8", "1/2"],
            0,
        ),
        Question(
            "What is 2/3 x 3/4?",
            ["5/12", "1/2", "6/7", "1/3"],
            1,
        ),
        Question(
            "What is 3/5 ÷ 1/2?",
            ["3/10", "6/5", "5/6", "2/5"],
            1,
        ),
        Question(
            "Which fraction is largest?",
            ["1/2", "2/5", "3/7", "4/9"],
            0,
        ),
        Question(
            "What is 1/4 of 20?",
            ["4", "5", "10", "15"],
            1,
        ),
        Question(
            "Which fraction is equivalent to 2/5?",
            ["4/10", "3/8", "5/7", "2/10"],
            0,
        ),
        Question(
            "Simplify 8/12 to its simplest form.",
            ["2/3", "3/4", "4/6", "1/2"],
            0,
        ),
        Question(
            "What is 5/6 + 1/2?",
            ["6/8", "4/3", "7/6", "3/4"],
            1,
        ),
        Question(
            "A rocket travels 3/4 mile in 1/2 hour. "
            "What is its speed in miles per hour?",
            ["3/8", "1 1/4", "1 1/2", "2/3"],
            2,
        ),
    ]
