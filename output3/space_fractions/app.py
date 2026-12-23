"""Tkinter desktop UI for Space Fractions."""

import tkinter as tk

from space_fractions.quiz import FractionQuiz

BG_COLOR = "#0b1026"
FG_COLOR = "#f0f4ff"
ACCENT_COLOR = "#7aa7ff"
CORRECT_COLOR = "#9be89b"
WRONG_COLOR = "#ff9b9b"


class SpaceFractionsApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Space Fractions")
        self.geometry("640x480")
        self.resizable(False, False)

        self.quiz = FractionQuiz()

        container = tk.Frame(self, bg=BG_COLOR)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for frame_class in (IntroFrame, QuizFrame, ResultsFrame):
            frame = frame_class(container, self)
            self.frames[frame_class.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("IntroFrame")

    def show_frame(self, name: str) -> None:
        frame = self.frames[name]
        if name == "QuizFrame":
            frame.reset()
        elif name == "ResultsFrame":
            frame.update_results()
        frame.tkraise()

    def start_quiz(self) -> None:
        self.quiz.restart()
        self.show_frame("QuizFrame")

    def show_results(self) -> None:
        self.show_frame("ResultsFrame")


class IntroFrame(tk.Frame):
    def __init__(self, parent: tk.Frame, app: SpaceFractionsApp) -> None:
        super().__init__(parent, bg=BG_COLOR)
        self.app = app

        tk.Label(
            self,
            text="🚀 SPACE FRACTIONS",
            font=("TkDefaultFont", 24, "bold"),
            bg=BG_COLOR,
            fg=ACCENT_COLOR,
        ).pack(pady=(60, 10))

        tk.Label(
            self,
            text="Mission Briefing",
            font=("TkDefaultFont", 16, "bold"),
            bg=BG_COLOR,
            fg=FG_COLOR,
        ).pack(pady=(0, 10))

        tk.Label(
            self,
            text=(
                "Welcome, Cadet!\n\n"
                "Your ship needs a fraction expert. "
                "Answer 10 questions to complete the mission."
            ),
            font=("TkDefaultFont", 12),
            bg=BG_COLOR,
            fg=FG_COLOR,
            justify="center",
        ).pack(pady=(0, 30))

        tk.Button(
            self,
            text="Start Mission",
            font=("TkDefaultFont", 14, "bold"),
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            activebackground=BG_COLOR,
            activeforeground=ACCENT_COLOR,
            command=app.start_quiz,
        ).pack(pady=10)

        tk.Button(
            self,
            text="Quit",
            font=("TkDefaultFont", 12),
            bg=BG_COLOR,
            fg=FG_COLOR,
            command=app.destroy,
        ).pack(pady=5)


class QuizFrame(tk.Frame):
    def __init__(self, parent: tk.Frame, app: SpaceFractionsApp) -> None:
        super().__init__(parent, bg=BG_COLOR)
        self.app = app

        self.question_label = tk.Label(
            self,
            text="",
            font=("TkDefaultFont", 15, "bold"),
            bg=BG_COLOR,
            fg=FG_COLOR,
            wraplength=560,
            justify="center",
        )
        self.question_label.pack(pady=(30, 20))

        self.choice_var = tk.StringVar(value="none")
        self.radio_buttons = []
        for index in range(4):
            radio = tk.Radiobutton(
                self,
                text="",
                variable=self.choice_var,
                value=str(index),
                bg=BG_COLOR,
                fg=FG_COLOR,
                selectcolor=BG_COLOR,
                activebackground=BG_COLOR,
                activeforeground=FG_COLOR,
                font=("TkDefaultFont", 12),
                anchor="w",
            )
            radio.pack(fill="x", padx=140, pady=2)
            self.radio_buttons.append(radio)

        self.feedback_label = tk.Label(
            self,
            text="",
            font=("TkDefaultFont", 12, "bold"),
            bg=BG_COLOR,
            fg=FG_COLOR,
        )
        self.feedback_label.pack(pady=(15, 5))

        self.submit_button = tk.Button(
            self,
            text="Submit Answer",
            font=("TkDefaultFont", 12, "bold"),
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            command=self.submit_answer,
        )
        self.submit_button.pack(pady=5)

        self.next_button = tk.Button(
            self,
            text="Next Question",
            font=("TkDefaultFont", 12),
            bg=BG_COLOR,
            fg=ACCENT_COLOR,
            command=self.go_next,
            state="disabled",
        )
        self.next_button.pack(pady=5)

    def reset(self) -> None:
        self.choice_var.set("none")
        self.feedback_label.config(text="", fg=FG_COLOR)
        self.submit_button.config(state="normal")
        self.next_button.config(state="disabled", text="Next Question")
        self._load_question()

    def _load_question(self) -> None:
        question = self.app.quiz.current_question
        self.question_label.config(
            text=(
                f"Question {self.app.quiz.question_number} "
                f"of {self.app.quiz.total_questions}\n\n{question.prompt}"
            )
        )
        for index, radio in enumerate(self.radio_buttons):
            radio.config(text=question.choices[index], value=str(index), state="normal")
        self.choice_var.set("none")

    def submit_answer(self) -> None:
        choice = self.choice_var.get()
        if choice == "none":
            self.feedback_label.config(text="Please choose an answer first.", fg=WRONG_COLOR)
            return

        question = self.app.quiz.current_question
        correct_text = question.choices[question.correct_index]
        selected_index = int(choice)
        is_correct = self.app.quiz.answer(selected_index)

        if is_correct:
            self.feedback_label.config(text="✅ Correct! Great work, Cadet.", fg=CORRECT_COLOR)
        else:
            self.feedback_label.config(
                text=f"❌ Not quite. The correct answer was: {correct_text}",
                fg=WRONG_COLOR,
            )

        self.submit_button.config(state="disabled")
        for radio in self.radio_buttons:
            radio.config(state="disabled")

        if self.app.quiz.finished:
            self.next_button.config(text="See Results", state="normal")
        else:
            self.next_button.config(text="Next Question", state="normal")

    def go_next(self) -> None:
        if self.app.quiz.finished:
            self.app.show_results()
        else:
            self.feedback_label.config(text="", fg=FG_COLOR)
            self.submit_button.config(state="normal")
            self.next_button.config(state="disabled")
            self._load_question()


class ResultsFrame(tk.Frame):
    def __init__(self, parent: tk.Frame, app: SpaceFractionsApp) -> None:
        super().__init__(parent, bg=BG_COLOR)
        self.app = app

        self.title_label = tk.Label(
            self,
            text="Mission Complete",
            font=("TkDefaultFont", 22, "bold"),
            bg=BG_COLOR,
            fg=ACCENT_COLOR,
        )
        self.title_label.pack(pady=(60, 10))

        self.score_label = tk.Label(
            self,
            text="",
            font=("TkDefaultFont", 16, "bold"),
            bg=BG_COLOR,
            fg=FG_COLOR,
        )
        self.score_label.pack(pady=(0, 15))

        self.message_label = tk.Label(
            self,
            text="",
            font=("TkDefaultFont", 12),
            bg=BG_COLOR,
            fg=FG_COLOR,
            wraplength=500,
            justify="center",
        )
        self.message_label.pack(pady=(0, 25))

        tk.Button(
            self,
            text="Play Again",
            font=("TkDefaultFont", 13, "bold"),
            bg=ACCENT_COLOR,
            fg=BG_COLOR,
            command=app.start_quiz,
        ).pack(pady=5)

        tk.Button(
            self,
            text="Quit",
            font=("TkDefaultFont", 12),
            bg=BG_COLOR,
            fg=FG_COLOR,
            command=app.destroy,
        ).pack(pady=5)

    def update_results(self) -> None:
        score = self.app.quiz.score
        total = self.app.quiz.total_questions
        percent = score / total * 100

        if percent == 100:
            message = "Outstanding, Commander! You have mastered Space Fractions."
        elif percent >= 80:
            message = "Great work, Cadet! Your mission was nearly perfect."
        elif percent >= 60:
            message = "Good effort. Your fraction skills are improving."
        else:
            message = "Keep training, Cadet. Review fractions and try again."

        self.score_label.config(text=f"Score: {score}/{total} ({percent:.0f}%)")
        self.message_label.config(text=message)


def main() -> None:
    app = SpaceFractionsApp()
    app.mainloop()
