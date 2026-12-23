# Space Fractions

A small desktop learning game for practicing sixth-grade fraction skills.
The game shows a short mission briefing, asks 10 multiple-choice fraction
questions, and finishes with a score and feedback.

The app uses Python's built-in Tkinter library, so no web browser or server
is required.

## Requirements

- Python 3.10 or newer
- Tkinter (included with standard Python on Windows and macOS; on Linux,
  install your distribution's `python3-tk` package if needed)

## Run the game

```bash
python main.py
```

## Run the tests

```bash
python -m pip install -r requirements.txt
python -m pytest
```

## Project layout

- `main.py` - application entry point
- `space_fractions/app.py` - Tkinter user interface
- `space_fractions/quiz.py` - pure quiz logic, no Tkinter code
- `tests/test_quiz.py` - pytest tests for the quiz logic
