import json

from pathlib import Path

from getpass import getpass

from openai import OpenAI

from tools import TOOLS, write_file, read_file

SYSTEM = """You are a coding agent. You build software only by calling tools.
Use write_file to create every file. Do not paste code in your replies.
Build the Space Fractions game described in the documents as a Python desktop app
with a window, using Tkinter. It must NOT be a web app.
Put the quiz logic in its own file with no Tkinter code, so it can be tested.
For Tkinter Radiobuttons, start the variable with a value that is not a choice (like "none"), so no option looks selected at the start.
Start with a short animated intro (about 8 seconds) drawn on a Tkinter Canvas, such as a rocket flying past stars, with a Skip button.
After the intro, show a main menu with Start Game, Help and Quit.
End with a screen that shows the score and feedback, with Play Again and Main Menu buttons.
After each answer, stay on the same question and show if it was right and what the correct answer is. Go to the next question only when the player clicks Next.
Shuffle the answer options, so the correct answer is not always in the same position. Make the window at least 800x700 so every button is visible.
Create: the source code, requirements.txt, README.md, pytest tests in a tests folder, and a pytest.ini with "pythonpath = ." so the pytest command works.
Keep the code simple and the files small.
When every file is written, reply with a short summary and call no tool."""

def run_agent(api_key, documentation, views, log):
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "Architecture documentation (JSON):\n" + documentation
            + "\n\nArchitecture views in PlantUML (JSON):\n" + views
            + "\n\nBuild the project now."},
    ]

    cost = 0
    for turn in range(40):
        response = client.chat.completions.create(
            model="deepseek-v4-pro",
            messages=messages,
            tools=TOOLS,
        )
        message = response.choices[0].message
        messages.append(message)
        usage = response.usage
        cache_hit = getattr(usage, "prompt_cache_hit_tokens", 0)
        new_input = usage.prompt_tokens - cache_hit
        cost = cost + (cache_hit * 0.044 + new_input * 1.32 + usage.completion_tokens * 3.96) / 1_000_000
        log(f"Turn {turn + 1}: cost so far ${cost:.4f}")

        if cost > 0.80:
            log("Stopped: budget limit reached")
            break

        if not message.tool_calls:
            log("AI says:", message.content)
            break

        for call in message.tool_calls:
            args = json.loads(call.function.arguments)
            log("The AI wants to use:", call.function.name)

            if call.function.name == "write_file":
                result = write_file(args["name"], args["content"])
            else:
                result = read_file(args["name"])

            log(result)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

if __name__ == "__main__":
    key = getpass("Paste your DeepSeek key, then press Enter (it stays invisible): ").strip()
    docs = Path("input/documentation.json").read_text(encoding="utf-8")
    diagrams = Path("input/views.json").read_text(encoding="utf-8")
    run_agent(key, docs, diagrams, print)