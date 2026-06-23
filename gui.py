import tkinter as tk
from tkinter import messagebox

from library import DigitalLibrary


library = DigitalLibrary()

library.add_book("datasets/python_book.txt")
library.add_book("datasets/data_structures.txt")
library.add_book("datasets/ai_book.txt")


def search_word():
    word = entry.get()

    result = library.search_word(word)

    if result:
        output.config(
            text="Found In:\n" + "\n".join(result)
        )
    else:
        output.config(text="Word Not Found")


root = tk.Tk()
root.title("Digital Library Search Engine")
root.geometry("500x300")

title = tk.Label(
    root,
    text="Digital Library Search",
    font=("Arial", 16)
)

title.pack(pady=10)

entry = tk.Entry(root, width=30)
entry.pack(pady=10)

button = tk.Button(
    root,
    text="Search",
    command=search_word
)

button.pack(pady=10)

output = tk.Label(root, text="")
output.pack(pady=20)

root.mainloop()