import tkinter as tk
from tkinter import filedialog
import queue
import threading

from agent import run_agent
from load_docs import load_docs
from tools import set_output

window = tk.Tk()
window.title("Space Agent")

# Row 0: the API key box (show="*" hides the key)
tk.Label(window, text="DeepSeek API key:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
key_box = tk.Entry(window, show="*", width=60)
key_box.grid(row=0, column=1, padx=5)


def add_row(row, label, ask):
    """One row: a label, a text box, and a Browse button."""
    tk.Label(window, text=label).grid(row=row, column=0, sticky="w", padx=5, pady=5)
    box = tk.Entry(window, width=60)
    box.grid(row=row, column=1, padx=5)

    def browse():
        path = ask()
        if path:
            box.delete(0, tk.END)
            box.insert(0, path)

    tk.Button(window, text="Browse", command=browse).grid(row=row, column=2, padx=5)
    return box


doc_box = add_row(1, "Architecture_Documentation.md:", filedialog.askopenfilename)
view_box = add_row(2, "Architecture_View.md:", filedialog.askopenfilename)
out_box = add_row(3, "Output folder:", filedialog.askdirectory)

messages_queue = queue.Queue()


def log(*parts):
    """The agent calls this. We put the text in a queue for the window."""
    messages_queue.put(" ".join(str(part) for part in parts))


def work():
    """Runs in the background so the window does not freeze."""
    try:
        docs, views = load_docs(view_box.get(), doc_box.get())
        set_output(out_box.get())
        run_agent(key_box.get().strip(), docs, views, log)
        log("Finished. Your project is in:", out_box.get())
    except Exception as error:
        log("Error:", error)


def start():
    """Runs when you click the Run button."""
    if not (key_box.get() and doc_box.get() and view_box.get() and out_box.get()):
        log("Please fill in all four boxes first.")
        return
    run_button.config(state="disabled")
    log("Starting the agent...")
    threading.Thread(target=work, daemon=True).start()


def show_messages():
    """Every 0.2 seconds, move new messages into the message box."""
    while not messages_queue.empty():
        log_box.insert(tk.END, messages_queue.get() + "\n")
        log_box.see(tk.END)
    window.after(200, show_messages)


run_button = tk.Button(window, text="Run agent", command=start)
run_button.grid(row=4, column=1, pady=10)

log_box = tk.Text(window, width=90, height=20)
log_box.grid(row=5, column=0, columnspan=3, padx=5, pady=5)

show_messages()

window.mainloop()