import tkinter as tk
from tkinter import filedialog

def focus_in(frame):
    frame.config(bg="#4285F4")

def focus_out(frame):
    frame.config(bg="#dadce0")

# click – tłumaczenie
def click(text_input, text_output):
    text = text_input.get("1.0", "end-1c")
    translated = text.upper()  # na razie fake tłumaczenie
    text_output.delete("1.0", "end")
    text_output.insert("1.0", translated)

# funkcja do otwierania pliku
def open_file(text_input):
    file_path = filedialog.askopenfilename(
        title="Wybierz plik",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        text_input.delete("1.0", "end")
        text_input.insert("1.0", content)

# funkcja do zapisu wyniku
def save_file(text_output):
    file_path = filedialog.asksaveasfilename(
        title="Zapisz plik",
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        content = text_output.get("1.0", "end-1c")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)