"""Space Fractions desktop app built with Tkinter."""

import random
import tkinter as tk

from quiz_logic import SpaceFractionsGame

BG = "midnight blue"
FG = "white"
ACCENT = "gold"


class SpaceFractionsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Space Fractions")
        self.root.geometry("800x700")
        self.root.minsize(800, 700)

        self.game = SpaceFractionsGame()
        self.frame = None
        self.intro_job = None
        self.intro_end_job = None
        self.intro_running = False

        self.show_intro()

    def _clear(self):
        if self.frame is not None:
            self.frame.destroy()
        self.frame = None

    def _stop_intro(self):
        self.intro_running = False
        if self.intro_job is not None:
            self.root.after_cancel(self.intro_job)
            self.intro_job = None
        if self.intro_end_job is not None:
            self.root.after_cancel(self.intro_end_job)
            self.intro_end_job = None

    # ------------------------------------------------------------------
    # Animated intro
    # ------------------------------------------------------------------
    def show_intro(self):
        self._stop_intro()
        self._clear()

        self.frame = tk.Frame(self.root, bg="black")
        self.frame.pack(fill="both", expand=True)

        canvas = tk.Canvas(self.frame, bg="black", highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        self.intro_canvas = canvas
        self.intro_tick = 0
        self.intro_running = True

        self.stars = []
        for _ in range(45):
            x = random.randint(0, 800)
            y = random.randint(20, 620)
            size = random.choice([1, 2, 3])
            star = canvas.create_oval(x, y, x + size, y + size, fill="white", outline="white")
            self.stars.append((star, random.uniform(1.0, 3.0)))

        self.rocket = self._draw_rocket(canvas, 80, 320)

        canvas.create_text(400, 90, text="Space Fractions", fill=ACCENT, font=("Arial", 38, "bold"))
        canvas.create_text(
            400,
            150,
            text="A fraction adventure beyond the stars",
            fill=FG,
            font=("Arial", 18),
        )

        skip = tk.Button(self.frame, text="Skip Intro", command=self.show_main_menu, bg="white", fg="black")
        skip.place(x=700, y=650)

        self.intro_job = self.root.after(30, self._animate_intro)
        self.intro_end_job = self.root.after(8000, self._finish_intro)

    def _draw_rocket(self, canvas, x, y):
        body = canvas.create_oval(x - 25, y - 30, x + 25, y + 30, fill="light gray", outline="white", width=2)
        nose = canvas.create_polygon(x + 15, y - 30, x + 55, y, x + 15, y + 30, fill="red", outline="white", width=2)
        window = canvas.create_oval(x - 5, y - 10, x + 10, y + 5, fill="deep sky blue", outline="white")
        flame = canvas.create_polygon(x - 25, y - 10, x - 50, y - 20, x - 50, y + 20, x - 25, y + 10, fill="orange", outline="yellow")
        fin_top = canvas.create_polygon(x - 15, y - 25, x - 30, y - 48, x - 5, y - 20, fill="red", outline="white")
        fin_bottom = canvas.create_polygon(x - 15, y + 25, x - 30, y + 48, x - 5, y + 20, fill="red", outline="white")
        return [body, nose, window, flame, fin_top, fin_bottom]

    def _animate_intro(self):
        if not self.intro_running:
            return

        self.intro_tick += 1
        canvas = self.intro_canvas

        for star, speed in self.stars:
            canvas.move(star, -speed, 0)
            x1, y1, x2, y2 = canvas.coords(star)
            if x2 < 0:
                width = x2 - x1
                canvas.coords(star, 820, y1, 820 + width, y2)

        for item in self.rocket:
            canvas.move(item, 5, 0)

        x1, y1, x2, y2 = canvas.coords(self.rocket[0])
        if x1 > 830:
            for item in self.rocket:
                canvas.move(item, -900, 0)

        self.intro_job = self.root.after(30, self._animate_intro)

    def _finish_intro(self):
        self.intro_end_job = None
        if not self.intro_running:
            return
        self.intro_running = False
        if self.intro_job is not None:
            self.root.after_cancel(self.intro_job)
            self.intro_job = None
        self.show_main_menu()

    # ------------------------------------------------------------------
    # Menus
    # ------------------------------------------------------------------
    def show_main_menu(self):
        self._stop_intro()
        self._clear()

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="both", expand=True)
        self.frame = frame

        tk.Label(frame, text="Space Fractions", bg=BG, fg=ACCENT, font=("Arial", 44, "bold")).pack(pady=60)
        tk.Label(frame, text="Train your fraction skills, astronaut!", bg=BG, fg=FG, font=("Arial", 18)).pack(pady=(0, 40))
        tk.Button(frame, text="Start Game", font=("Arial", 18), width=18, command=self.start_game).pack(pady=12)
        tk.Button(frame, text="Help", font=("Arial", 18), width=18, command=self.show_help).pack(pady=12)
        tk.Button(frame, text="Quit", font=("Arial", 18), width=18, command=self.root.destroy).pack(pady=12)

    def show_help(self):
        self._stop_intro()
        self._clear()

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="both", expand=True)
        self.frame = frame

        tk.Label(frame, text="How to Play", bg=BG, fg=ACCENT, font=("Arial", 32, "bold")).pack(pady=30)

        help_text = (
            "1. Click Start Game to begin.\n\n"
            "2. Read each fraction question and choose an answer.\n\n"
            "3. Click Submit. You will stay on the same question and see whether you were right.\n\n"
            "4. Click Next to go to the next question.\n\n"
            "5. After the last question, view your score and choose Play Again or Main Menu."
        )
        tk.Label(
            frame,
            text=help_text,
            bg=BG,
            fg=FG,
            font=("Arial", 16),
            justify="left",
            wraplength=700,
        ).pack(pady=20)
        tk.Button(frame, text="Back to Menu", font=("Arial", 16), width=18, command=self.show_main_menu).pack(pady=30)

    # ------------------------------------------------------------------
    # Game flow
    # ------------------------------------------------------------------
    def start_game(self):
        self.game.start()
        self.show_question()

    def show_question(self):
        self._stop_intro()
        self._clear()

        question = self.game.current_question
        if question is None:
            self.show_end()
            return

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="both", expand=True)
        self.frame = frame
        current, total = self.game.get_progress()

        tk.Label(frame, text=f"Question {current} of {total}", bg=BG, fg=FG, font=("Arial", 16)).pack(pady=(20, 0))
        self.score_label = tk.Label(frame, text=f"Score: {self.game.score}", bg=BG, fg=ACCENT, font=("Arial", 16, "bold"))
        self.score_label.pack(pady=(5, 20))

        tk.Label(
            frame,
            text=question.prompt,
            bg=BG,
            fg=ACCENT,
            font=("Arial", 26, "bold"),
            wraplength=700,
        ).pack(pady=30)

        self.answer_var = tk.StringVar(value="none")

        options_frame = tk.Frame(frame, bg=BG)
        options_frame.pack(pady=10)

        self.option_buttons = []
        for option in question.options:
            rb = tk.Radiobutton(
                options_frame,
                text=option,
                variable=self.answer_var,
                value=option,
                bg=BG,
                fg=FG,
                selectcolor="black",
                activebackground=BG,
                activeforeground=ACCENT,
                font=("Arial", 16),
                anchor="w",
                width=30,
            )
            rb.pack(anchor="w", pady=5)
            self.option_buttons.append(rb)

        self.feedback_label = tk.Label(frame, text="", bg=BG, fg=FG, font=("Arial", 16, "bold"), wraplength=700)
        self.feedback_label.pack(pady=20)

        buttons = tk.Frame(frame, bg=BG)
        buttons.pack(pady=20)

        self.submit_button = tk.Button(buttons, text="Submit", font=("Arial", 16), width=12, command=self.submit_answer)
        self.submit_button.pack(side="left", padx=10)

        self.next_button = tk.Button(buttons, text="Next", font=("Arial", 16), width=12, state="disabled", command=self.next_question)
        self.next_button.pack(side="left", padx=10)

    def submit_answer(self):
        selected = self.answer_var.get()
        if selected == "none":
            self.feedback_label.config(text="Please choose an answer first.", fg="orange")
            return

        correct = self.game.submit_answer(selected)
        self.submit_button.config(state="disabled")
        self.next_button.config(state="normal")
        for rb in self.option_buttons:
            rb.config(state="disabled")

        self.score_label.config(text=f"Score: {self.game.score}")

        if correct:
            self.feedback_label.config(text="Correct! Great job, astronaut!", fg="#7CFC00")
        else:
            correct_answer = self.game.current_question.correct_answer
            self.feedback_label.config(
                text=f"Not quite. The correct answer is {correct_answer}.",
                fg="#FF6B6B",
            )

    def next_question(self):
        self.game.next_question()
        if self.game.is_finished():
            self.show_end()
        else:
            self.show_question()

    def show_end(self):
        self._stop_intro()
        self._clear()

        frame = tk.Frame(self.root, bg=BG)
        frame.pack(fill="both", expand=True)
        self.frame = frame

        score = self.game.score
        total = len(self.game.questions)

        tk.Label(frame, text="Mission Complete!", bg=BG, fg=ACCENT, font=("Arial", 36, "bold")).pack(pady=50)
        tk.Label(frame, text=f"Your score: {score} / {total}", bg=BG, fg=FG, font=("Arial", 30, "bold")).pack(pady=20)

        if score == total:
            feedback = "Perfect! You are a Fraction Commander!"
        elif score >= total / 2:
            feedback = "Good work! Keep practicing to reach the stars."
        else:
            feedback = "Don't give up! Try another launch."

        tk.Label(frame, text=feedback, bg=BG, fg=ACCENT, font=("Arial", 20), wraplength=700).pack(pady=20)

        buttons = tk.Frame(frame, bg=BG)
        buttons.pack(pady=40)
        tk.Button(buttons, text="Play Again", font=("Arial", 16), width=14, command=self.start_game).pack(side="left", padx=15)
        tk.Button(buttons, text="Main Menu", font=("Arial", 16), width=14, command=self.show_main_menu).pack(side="left", padx=15)


if __name__ == "__main__":
    root = tk.Tk()
    app = SpaceFractionsApp(root)
    root.mainloop()
