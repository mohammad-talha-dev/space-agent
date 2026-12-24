"""Quiz logic for Space Fractions.

This file intentionally has no Tkinter imports so the game logic can be
tested without a display.
"""

from dataclasses import dataclass
import random


@dataclass
class Question:
    prompt: str
    options: list
    correct_answer: str


DEFAULT_QUESTIONS = [
    Question("What is 1/2 + 1/4?", ["3/4", "2/6", "1/8", "3/8"], "3/4"),
    Question("What is 2/3 - 1/6?", ["1/2", "1/3", "1/6", "2/6"], "1/2"),
    Question("What is 3/5 x 1/2?", ["3/10", "4/7", "2/5", "3/5"], "3/10"),
    Question("What is 3/4 divided by 1/2?", ["3/2", "2/3", "3/8", "1/2"], "3/2"),
    Question("Which fraction is equivalent to 1/3?", ["2/6", "1/4", "3/6", "2/3"], "2/6"),
    Question("What is 1/4 of 20?", ["5", "4", "10", "25"], "5"),
    Question("Which fraction is the largest?", ["3/4", "1/2", "2/5", "5/8"], "3/4"),
    Question("What is 2/5 + 1/10?", ["1/2", "3/10", "2/15", "3/5"], "1/2"),
]


class SpaceFractionsGame:
    """Holds the state for one run through the fraction questions."""

    def __init__(self, questions=None):
        if questions is None:
            self.questions = list(DEFAULT_QUESTIONS)
        else:
            self.questions = [
                q if isinstance(q, Question) else Question(q["prompt"], q["options"], q["correct_answer"])
                for q in questions
            ]
        self.score = 0
        self.current_index = 0
        self.current_question = None
        self.answered = False
        self.prepare_current_question()

    def start(self):
        """Reset the game to the first question."""
        self.score = 0
        self.current_index = 0
        self.answered = False
        self.prepare_current_question()

    def prepare_current_question(self):
        """Create a shuffled copy of the current question."""
        if self.current_index < len(self.questions):
            question = self.questions[self.current_index]
            options = list(question.options)
            random.shuffle(options)
            self.current_question = Question(question.prompt, options, question.correct_answer)
        else:
            self.current_question = None
        self.answered = False

    def submit_answer(self, selected):
        """Check an answer and update the score once per question."""
        if self.current_question is None or self.answered:
            return None
        correct = selected == self.current_question.correct_answer
        if correct:
            self.score += 1
        self.answered = True
        return correct

    def next_question(self):
        """Advance to the next question and shuffle its options."""
        self.current_index += 1
        self.prepare_current_question()

    def is_finished(self):
        return self.current_index >= len(self.questions)

    def get_progress(self):
        """Return (current_question_number, total_questions)."""
        return self.current_index + 1, len(self.questions)
