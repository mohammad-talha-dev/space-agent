from pathlib import Path

# The agent may only create files inside this folder
OUTPUT = Path("output").resolve()

def set_output(folder):
    """Let the window choose where the project is saved."""
    global OUTPUT
    OUTPUT = Path(folder).resolve()


def safe_path(name):
    """Stop the AI from touching files outside the output folder."""
    path = (OUTPUT / name).resolve()
    if not path.is_relative_to(OUTPUT):
        raise ValueError("Not allowed: " + name)
    return path


def write_file(name, content):
    path = safe_path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "Saved " + name

def read_file(name):
    path = safe_path(name)
    return path.read_text(encoding="utf-8")


# The menu of tools that we show to the AI
TOOLS = [
    # Item 1: write_file
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Create or replace a file in the project.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "File path, e.g. src/main.py"},
                    "content": {"type": "string", "description": "The full text of the file"},
                },
                "required": ["name", "content"],
            },
        },
    },
    # Item 2: read_file
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a file in the project and return its text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "File path, e.g. src/main.py"},
                },
                "required": ["name"],
            },
        },
    },
]


# This part runs only when you start tools.py directly
if __name__ == "__main__":
    print(write_file("test.txt", "Hello from my agent"))
    print(read_file("test.txt"))
    print("Tools on the menu:", len(TOOLS))
