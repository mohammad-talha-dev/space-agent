# Space Fractions

A Python desktop game for practicing fraction skills. The app is built with
Tkinter and is **not** a web app.

## Requirements

- Python 3.9+
- Tkinter (included with most Python installers)

On some Linux systems you may need to install Tkinter separately, for example:

```bash
sudo apt-get install python3-tk
```

## Install

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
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

1. Watch the short animated intro or click **Skip Intro**.
2. From the main menu choose **Start Game**, **Help**, or **Quit**.
3. For each question, choose an answer and click **Submit**.
4. Read the feedback. The correct answer is shown after each question.
5. Click **Next** to go to the next question.
6. At the end, view your score and choose **Play Again** or **Main Menu**.

## Project structure

- `main.py` - Tkinter user interface and animated intro.
- `quiz_logic.py` - Pure game logic with no Tkinter code.
- `tests/test_quiz_logic.py` - Pytest tests for the game logic.
- `pytest.ini` - Pytest configuration.
- `requirements.txt` - Python dependencies.
