import tkinter as tk
from tkinter import simpledialog


def get_mood_from_user():
    root = tk.Tk()
    root.withdraw()
    mood = simpledialog.askstring(
        "Wallpaper AI",
        "How do u feel today"
    )
    root.destroy()
    print(mood)
get_mood_from_user()


