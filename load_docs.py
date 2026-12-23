import json
import re
from pathlib import Path

def load_docs(view_file, doc_file):

    # Read the whole file as text
    text = Path(view_file).read_text(encoding="utf-8")

    # Find every diagram between @startuml and @enduml
    pattern = r"@startuml (\w+)\n(.*?)@enduml"
    matches = re.findall(pattern, text, re.DOTALL)

    diagrams = []
    for name, body in matches:
        diagrams.append({"name": name, "content": body})

    print("Diagrams found:", len(diagrams))
    # Read the second document and split it into sections
    doc = Path(doc_file).read_text(encoding="utf-8")
    parts = re.findall(r"^# ([A-L]\. .+?)\n(.*?)(?=^# |\Z)", doc, re.DOTALL | re.MULTILINE)

    sections = []
    for title, content in parts:
            sections.append({"title": title, "content": content})

    print("Sections found:", len(sections))
    return json.dumps(sections, indent=2), json.dumps(diagrams, indent=2)

if __name__ == "__main__":
    docs, views = load_docs("input/Architecture_View.md", "input/Architecture_Documentation.md")
    Path("input/documentation.json").write_text(docs, encoding="utf-8")
    Path("input/views.json").write_text(views, encoding="utf-8")