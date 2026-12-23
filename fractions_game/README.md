# Space Fractions

A small desktop fraction-practice game built with Python and Tkinter.

The game shows a short animated rocket intro, a main menu, a set of
sixth-grade fraction questions, and an ending score screen with feedback.

## Requirements

- Python 3.10+ with Tkinter (included in the standard Python installer on
  Windows and macOS, and available through your package manager on Linux)
- pytest is needed only for running the tests

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Test

```bash
pytest
```

## Controls

1. Watch the intro or click **Skip Intro**.
2. Click **Start Game**.
3. Choose an answer and click **Submit**.
4. Read the feedback, then click **Next**.
5. On the ending screen, click **Play Again** or **Main Menu**.

## Project structure

```text
main.py                  Entry point
space_fractions/
  __init__.py
  quiz.py                Pure quiz logic, no Tkinter code
  app.py                 Tkinter screens and animation
tests/
  test_quiz.py           pytest tests for quiz logic
pytest.ini               pytest configuration
requirements.txt         Python test dependency
```
