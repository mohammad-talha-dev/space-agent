"""Tkinter desktop UI for Space Fractions."""

import math
import random
import time
import tkinter as tk
from tkinter import messagebox

from .quiz import Quiz, create_questions, score_feedback

BG = "#0b1026"
FG = "#e0f7fa"
BTN_BG = "#1e3a8a"
BTN_FG = "white"
BTN_ACTIVE = "#3b82f6"
CORRECT_COLOR = "#7CFC00"
WRONG_COLOR = "#ff6b6b"


class SpaceFractionsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Space Fractions")
        self.geometry("800x700")
        self.minsize(800, 700)
        self.configure(bg=BG)

        self.container = tk.Frame(self, bg=BG)
        self.container.pack(fill="both", expand=True)

        self.show_intro()

    def _clear_container(self):
        for child in self.container.winfo_children():
            child.destroy()

    def show_intro(self):
        self._clear_container()
        IntroFrame(self.container, self, on_done=self.show_menu)

    def show_menu(self):
        self._clear_container()
        MenuFrame(self.container, self)

    def show_game(self):
        self._clear_container()
        GameFrame(self.container, self, Quiz(create_questions()))

    def show_end(self, score, total):
        self._clear_container()
        EndFrame(self.container, self, score, total)


class IntroFrame(tk.Frame):
    """Animated canvas intro with moving stars and a flying rocket."""

    INTRO_SECONDS = 8

    def __init__(self, parent, controller, on_done):
        super().__init__(parent, bg="black")
        self.controller = controller
        self.on_done = on_done
        self.finished = False
        self.start_time = time.time()
        self.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.skip_button = tk.Button(
            self,
            text="Skip Intro",
            command=self.finish,
            font=("Helvetica", 12),
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        )
        self.skip_button.place(x=680, y=20)

        self.stars = [
            {
                "x": random.randint(0, 800),
                "y": random.randint(0, 650),
                "size": random.randint(1, 3),
                "speed": random.uniform(1.0, 4.0),
            }
            for _ in range(60)
        ]

        self.after(50, self.tick)

    def tick(self):
        if self.finished:
            return

        elapsed = time.time() - self.start_time
        canvas = self.canvas
        canvas.delete("all")

        # Moving stars.
        for star in self.stars:
            star["x"] -= star["speed"]
            if star["x"] < -5:
                star["x"] = random.randint(800, 900)
                star["y"] = random.randint(0, 650)
            size = star["size"]
            canvas.create_oval(
                star["x"],
                star["y"],
                star["x"] + size,
                star["y"] + size,
                fill="white",
                outline="",
            )

        # Planet in the corner.
        canvas.create_oval(620, 520, 760, 660, fill="#1d4ed8", outline="#60a5fa")
        canvas.create_oval(650, 550, 730, 630, fill="#3b82f6", outline="")

        # Rocket path.
        x = 60 + elapsed * 85
        y = 300 + math.sin(elapsed * 2.4) * 70
        self._draw_rocket(canvas, x, y)

        canvas.create_text(
            400,
            80,
            text="Space Fractions",
            fill=FG,
            font=("Helvetica", 30, "bold"),
        )

        if elapsed >= self.INTRO_SECONDS:
            self.finish()
            return

        self.after(50, self.tick)

    def _draw_rocket(self, canvas, x, y):
        # Flame.
        canvas.create_polygon(
            x - 12, y - 14, x - 30, y, x - 12, y + 14,
            fill="#f97316", outline="#fbbf24",
        )
        canvas.create_polygon(
            x - 12, y - 6, x - 24, y, x - 12, y + 6,
            fill="#fde047", outline="",
        )
        # Fins.
        canvas.create_polygon(
            x - 14, y - 20, x - 26, y - 32, x - 4, y - 16,
            fill="#ef4444", outline="",
        )
        canvas.create_polygon(
            x - 14, y + 20, x - 26, y + 32, x - 4, y + 16,
            fill="#ef4444", outline="",
        )
        # Body.
        canvas.create_oval(
            x - 18, y - 22, x + 28, y + 22,
            fill="#f8fafc", outline="#cbd5e1",
        )
        # Nose.
        canvas.create_polygon(
            x + 28, y - 22, x + 28, y + 22, x + 52, y,
            fill="#ef4444", outline="#b91c1c",
        )
        # Window.
        canvas.create_oval(
            x + 2, y - 8, x + 18, y + 8,
            fill="#38bdf8", outline="#0284c7",
        )

    def finish(self):
        if self.finished:
            return
        self.finished = True
        self.destroy()
        self.on_done()


class MenuFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller
        self.pack(fill="both", expand=True)

        tk.Label(
            self,
            text="🚀 Space Fractions",
            font=("Helvetica", 32, "bold"),
            bg=BG,
            fg=FG,
        ).pack(pady=(90, 10))

        tk.Label(
            self,
            text="Practice fraction skills on a journey through space.",
            font=("Helvetica", 16),
            bg=BG,
            fg="#cbd5e1",
        ).pack(pady=(0, 40))

        tk.Button(
            self,
            text="Start Game",
            command=controller.show_game,
            font=("Helvetica", 16),
            width=18,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        ).pack(pady=10)

        tk.Button(
            self,
            text="Help",
            command=self.show_help,
            font=("Helvetica", 16),
            width=18,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        ).pack(pady=10)

        tk.Button(
            self,
            text="Quit",
            command=controller.destroy,
            font=("Helvetica", 16),
            width=18,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        ).pack(pady=10)

    def show_help(self):
        messagebox.showinfo(
            "Space Fractions Help",
            "Choose an answer for each fraction question and click Submit.\n\n"
            "After Submit, you will see whether your answer was correct and "
            "the correct answer. Click Next to continue.\n\n"
            "Your final score is shown at the end. Good luck, space cadet!",
        )


class GameFrame(tk.Frame):
    def __init__(self, parent, controller, quiz):
        super().__init__(parent, bg=BG)
        self.controller = controller
        self.quiz = quiz
        self.pack(fill="both", expand=True)

        tk.Label(
            self,
            text="Space Fractions",
            font=("Helvetica", 26, "bold"),
            bg=BG,
            fg=FG,
        ).pack(pady=(25, 5))

        self.score_var = tk.StringVar()
        tk.Label(
            self,
            textvariable=self.score_var,
            font=("Helvetica", 14),
            bg=BG,
            fg="#fbbf24",
        ).pack(pady=(0, 10))

        self.question_label = tk.Label(
            self,
            text="",
            font=("Helvetica", 20),
            bg=BG,
            fg="white",
            wraplength=700,
            justify="center",
        )
        self.question_label.pack(pady=20)

        self.radio_frame = tk.Frame(self, bg=BG)
        self.radio_frame.pack(pady=10)

        # Start with a value that is not one of the answer choices.
        self.answer_var = tk.StringVar(value="none")
        self.radio_buttons = []

        self.feedback_label = tk.Label(
            self,
            text="",
            font=("Helvetica", 16),
            bg=BG,
            fg="#ffd166",
            wraplength=700,
            justify="center",
        )
        self.feedback_label.pack(pady=15)

        button_frame = tk.Frame(self, bg=BG)
        button_frame.pack(pady=20)

        self.submit_button = tk.Button(
            button_frame,
            text="Submit",
            command=self.submit_answer,
            font=("Helvetica", 14),
            width=12,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        )
        self.submit_button.grid(row=0, column=0, padx=10)

        self.next_button = tk.Button(
            button_frame,
            text="Next",
            command=self.next_question,
            font=("Helvetica", 14),
            width=12,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
            state=tk.DISABLED,
        )
        self.next_button.grid(row=0, column=1, padx=10)

        self.render_question()

    def render_question(self):
        for button in self.radio_buttons:
            button.destroy()
        self.radio_buttons.clear()

        self.answer_var.set("none")
        self.feedback_label.config(text="")

        question = self.quiz.current_question()
        total = self.quiz.total_questions
        self.question_label.config(
            text=f"Question {self.quiz.current_index + 1} of {total}\n\n{question.prompt}"
        )
        self.score_var.set(f"Score: {self.quiz.score}")

        for option in self.quiz.current_options():
            radio = tk.Radiobutton(
                self.radio_frame,
                text=option,
                variable=self.answer_var,
                value=option,
                font=("Helvetica", 15),
                bg=BG,
                fg=FG,
                activebackground=BG,
                activeforeground="white",
                selectcolor=BG,
                anchor="w",
                cursor="hand2",
            )
            radio.pack(anchor="w", pady=4)
            self.radio_buttons.append(radio)

        self.submit_button.config(state=tk.NORMAL)
        self.next_button.config(state=tk.DISABLED)

    def submit_answer(self):
        selected = self.answer_var.get()
        if selected == "none":
            self.feedback_label.config(text="Please choose an answer first.")
            return

        is_correct = self.quiz.submit_answer(selected)
        if is_correct:
            self.feedback_label.config(text="Correct! 🚀", fg=CORRECT_COLOR)
        else:
            self.feedback_label.config(
                text=f"Not quite. The correct answer is: {self.quiz.correct_answer()}",
                fg=WRONG_COLOR,
            )

        self.score_var.set(f"Score: {self.quiz.score}")
        self.submit_button.config(state=tk.DISABLED)
        for button in self.radio_buttons:
            button.config(state=tk.DISABLED)
        self.next_button.config(state=tk.NORMAL)

    def next_question(self):
        self.quiz.next_question()
        if self.quiz.is_finished():
            self.controller.show_end(self.quiz.score, self.quiz.total_questions)
        else:
            self.render_question()


class EndFrame(tk.Frame):
    def __init__(self, parent, controller, score, total):
        super().__init__(parent, bg=BG)
        self.controller = controller
        self.pack(fill="both", expand=True)

        tk.Label(
            self,
            text="Mission Complete!",
            font=("Helvetica", 30, "bold"),
            bg=BG,
            fg=FG,
        ).pack(pady=(90, 15))

        tk.Label(
            self,
            text=f"Score: {score} out of {total}",
            font=("Helvetica", 22),
            bg=BG,
            fg="white",
        ).pack(pady=10)

        tk.Label(
            self,
            text=score_feedback(score, total),
            font=("Helvetica", 17),
            bg=BG,
            fg="#fbbf24",
            wraplength=620,
            justify="center",
        ).pack(pady=20)

        tk.Button(
            self,
            text="Play Again",
            command=controller.show_game,
            font=("Helvetica", 16),
            width=18,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        ).pack(pady=10)

        tk.Button(
            self,
            text="Main Menu",
            command=controller.show_menu,
            font=("Helvetica", 16),
            width=18,
            bg=BTN_BG,
            fg=BTN_FG,
            activebackground=BTN_ACTIVE,
            relief="flat",
            cursor="hand2",
        ).pack(pady=10)
