"""Core quiz logic for Space Fractions.

This module intentionally has no Tkinter code so it can be tested easily.
"""

from dataclasses import dataclass, field
import random
from typing import List, Optional


@dataclass(frozen=True)
class Question:
    prompt: str
    correct_answer: str
    wrong_answers: List[str] = field(default_factory=list)


class Quiz:
    """A small state machine for a fraction quiz."""

    def __init__(self, questions: List[Question], seed: Optional[int] = None):
        self.questions = list(questions)
        self.current_index = 0
        self.score = 0
        self.answered = False
        self.last_answer_correct: Optional[bool] = None
        self._rng = random.Random(seed)
        self._options: List[str] = []

        if self.questions:
            self._options = self._build_options()

    def _build_options(self) -> List[str]:
        question = self.questions[self.current_index]
        options = list(question.wrong_answers) + [question.correct_answer]
        self._rng.shuffle(options)
        return options

    def current_question(self) -> Optional[Question]:
        if self.is_finished():
            return None
        return self.questions[self.current_index]

    def current_options(self) -> List[str]:
        return list(self._options)

    def correct_answer(self) -> str:
        question = self.current_question()
        return question.correct_answer if question else ""

    def submit_answer(self, answer: str) -> bool:
        """Record the answer for the current question.

        Returns True when the answer is correct. Only the first submission for
        a question can change the score.
        """
        question = self.current_question()
        if question is None:
            return False

        if self.answered:
            return bool(self.last_answer_correct)

        self.last_answer_correct = answer == question.correct_answer
        self.answered = True
        if self.last_answer_correct:
            self.score += 1
        return self.last_answer_correct

    def next_question(self) -> Optional[Question]:
        """Advance to the next question after the current one is answered."""
        if self.is_finished() or not self.answered:
            return None

        self.current_index += 1
        self.answered = False
        self.last_answer_correct = None

        if self.is_finished():
            self._options = []
            return None

        self._options = self._build_options()
        return self.current_question()

    def is_finished(self) -> bool:
        return self.current_index >= len(self.questions)

    @property
    def total_questions(self) -> int:
        return len(self.questions)


def score_feedback(score: int, total: int) -> str:
    """Return a short feedback message for an ending score."""
    if total <= 0:
        return "No questions completed."

    percentage = score / total
    if percentage >= 1.0:
        return "Out of this world! A perfect score!"
    if percentage >= 0.75:
        return "Great job, space cadet!"
    if percentage >= 0.5:
        return "Good effort! Keep practicing."
    return "Keep training at the Space Fractions Academy!"


def create_questions() -> List[Question]:
    """Create the built-in sixth-grade fraction question set."""
    return [
        Question("1/2 + 1/4 = ?", "3/4", ["2/6", "1/8", "2/4"]),
        Question("3/4 - 1/4 = ?", "1/2", ["1/4", "1", "3/4"]),
        Question("2/3 × 3/4 = ?", "1/2", ["5/7", "6/7", "2/12"]),
        Question("3/5 ÷ 1/2 = ?", "6/5", ["3/10", "5/6", "2/5"]),
        Question("Which fraction is equivalent to 1/2?", "3/6", ["2/3", "3/4", "1/3"]),
        Question("5/6 - 1/3 = ?", "1/2", ["1/3", "2/3", "4/6"]),
        Question("1/3 + 1/6 = ?", "1/2", ["1/9", "2/6", "1/6"]),
        Question("4/5 × 1/2 = ?", "2/5", ["3/5", "1/5", "4/7"]),
    ]
