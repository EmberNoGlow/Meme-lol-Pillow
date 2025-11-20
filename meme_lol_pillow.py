import tkinter as tk
from tkinter import PhotoImage
import random
import os
from PIL import Image, ImageTk

def get_random_meme(folder_path):
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    if not files:
        return None
    return os.path.join(folder_path, random.choice(files))

def close_window(root):
    root.destroy()

def main():
    memes_folder = 'memes'
    meme_path = get_random_meme(memes_folder)

    if not meme_path:
        print("No memes found in the 'memes' folder!")
        return

    root = tk.Tk()
    root.title("Random Meme")

    img = Image.open(meme_path)
    img = img.resize((500, 500), Image.LANCZOS)
    img = ImageTk.PhotoImage(img)

    panel = tk.Label(root, image=img)
    panel.image = img  # Keep a reference to avoid garbage collection
    panel.pack(side="bottom", fill="both", expand="yes")

    # Close the window after 1 seconds
    root.after(1000, close_window, root)

    root.mainloop()

if __name__ == "__main__":
    main()