# Space Agent

Space Agent is a small code agent for Windows. It reads two architecture documents and writes a complete software project from them, using the DeepSeek V4 Pro model through the official API.

In this repository, the documents describe **Space Fractions**, a game that helps sixth-grade students practise fractions. The agent writes the game's source code, `requirements.txt`, README and tests.

## Where is the coding agent?

The coding agent is written in Python. Its main code is `agent.py`, with its tools in `tools.py`, its window in `gui.py` and its input reader in `load_docs.py`. `dist/SpaceAgent.exe` is the same agent as a Windows app. The folders `fractions_game/` and `video_game2/` contain games that the agent generated.

## Use the app

You need Windows, an internet connection and a DeepSeek API key with some balance. You do not need Python to run `SpaceAgent.exe`.

1. Open the `dist` folder and double-click `SpaceAgent.exe`.
2. Paste your DeepSeek API key. The key is hidden on the screen and is not saved to a file.
3. Choose `Architecture_Documentation.md`.
4. Choose `Architecture_View.md`.
5. Choose an empty output folder.
6. Click **Run agent** and wait until the message box says `Finished`.

The new project is now in your output folder.

## How it works

```text
Two .md files -> JSON -> DeepSeek V4 Pro <-> tools (write_file, read_file) -> game project
```

1. **Prepare the input.** `load_docs.py` turns the documentation into JSON sections and the PlantUML views into JSON diagrams.
2. **Ask the model.** The agent sends the JSON, its instructions and a list of two tools to DeepSeek V4 Pro.
3. **Run the tools.** The model does not touch the computer itself. It asks for `write_file` or `read_file`, and the agent runs the tool and sends back the result.
4. **Repeat.** This loop continues until the model stops asking for tools.

### Safety limits

- The tools can only read and write inside the chosen output folder.
- The agent stops when its estimated cost goes above $0.80.
- The agent stops after 40 turns.

### Files

| File | Purpose |
| --- | --- |
| `gui.py` | The window. The agent runs in a background thread, so the window does not freeze. |
| `agent.py` | The instructions, the agent loop and the cost counter |
| `tools.py` | The two tools and the output folder check |
| `load_docs.py` | Converts the two input documents to JSON |
| `input/` | The two input documents and their JSON versions |
| `fractions_game/` | A game made by the agent |
| `video_game2/` | The game made by the agent in the demo video |

## Run the generated games

The games need Python 3.10 or newer. They use Tkinter, which is included with standard Python on Windows.

Double-click `main.py` in the `fractions_game` folder, or run:

```powershell
cd fractions_game
python main.py
```

The game has an animated intro, a main menu with help, eight fraction questions with mixed answer order, and a final score with feedback.

To run its tests:

```powershell
cd fractions_game
python -m pip install -r requirements.txt
pytest
```

The same commands work for `video_game2`. Change the folder name in the first line.

## Results of real runs

`SpaceAgent.exe` made each game in one run:

| Measure | `fractions_game/` | `video_game2/` (demo video) |
| --- | --- | --- |
| Turns | 2 | 2 |
| Estimated cost | $0.0678 | $0.0666 |
| Tests | 11 passed | 7 passed |

The model can write different code each time, so another run may give a different project and a different cost.

## Design decision: desktop app, not web app

The architecture documents describe a web system with microservices. The required result for this task is a desktop app, so the agent is told to build the game with Tkinter. The game keeps the main flow from the documents: an animated introduction, a main menu, fraction questions, and an ending with a score and feedback. It does not include the servers, databases or user accounts.

## Run or build from source

Python 3.12 was used for development.

```powershell
python -m pip install openai pyinstaller
python gui.py
```

To build the `.exe`:

```powershell
pyinstaller --onefile --windowed --name SpaceAgent gui.py
```

The new file is `dist/SpaceAgent.exe`.
