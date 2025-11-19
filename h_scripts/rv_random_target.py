# -*- coding: utf-8 -*-
#stolen from https://bitbucket.org/napalmhorn/1-file-rv
import os
import random
import tkinter as tk
from tkinter import filedialog, messagebox, Scrollbar, RIGHT
from PIL import Image, ImageTk




def select_random_image():
    directory = filedialog.askdirectory(title="Select Directory with Images")

    if not directory:
        messagebox.showwarning("Warning", "No directory selected.")
        return

    image_files = []
    for root, _, files in os.walk(directory):
        for filename in files:
            if filename.lower().endswith((".png", ".jpg", ".jpeg", ".gif")):
                image_files.append(os.path.join(root, filename))

    if not image_files:
        messagebox.showwarning(
            "Warning", "No image files found in the selected directory."
        )
        return

    random_image_path = random.choice(image_files)
    display_image(random_image_path)


def make_target_number(prefix="", length=8):
    retry = True
    while retry:
        if prefix:
            if len(prefix) < 4:
                target_number = f"{prefix}{make_sn(length)}"
            else:
                target_number = f"{prefix}-{make_sn(length)}"
        else:
            target_number = f"{make_sn(length)}"
        retry = False
    return target_number


def make_sn(length):
    l = int(float(length))
    if l == 3:
        return random.randint(111, 999)
    elif l == 4:
        return random.randint(1111, 9999)
    elif l == 5:
        return f"{random.randint(1,9)}-{random.randint(1111,9999)}"
    elif l == 6:
        return f"{random.randint(11,99)}-{random.randint(1111,9999)}"
    elif l == 7:
        return f"{random.randint(111,999)}-{random.randint(1111,9999)}"
    elif l == 8:
        return f"{random.randint(1111,9999)}-{random.randint(1111,9999)}"
    elif l == 9:
        return f"{random.randint(1,9)}-{random.randint(1111,9999)}-{random.randint(1111,9999)}"
    elif l == 10:
        return f"{random.randint(11,99)}-{random.randint(1111,9999)}-{random.randint(1111,9999)}"
    else:
        print(f"length must be like x, where: 3 <= x <= 10")
        raise ValueError()


def resize_w_ratio(img, mywidth=720):
    wpercent = mywidth / float(img.size[0])
    hsize = int((float(img.size[1]) * float(wpercent)))
    img = img.resize((mywidth, hsize), Image.ANTIALIAS)
    return img


def display_image(image_path):
    window = tk.Toplevel(root)
    window.title("RV Trainer on late selected random Image")
    window.geometry("600x600")

    # text of image path
    image_path_txt = tk.Label(window, text=f"Target image is: {image_path}")
    image_path_txt.pack()

    # copy image path to clipboard
    copy_button = tk.Button(
        window,
        text="Copy Image Path",
        command=lambda x=window, y=image_path: copy_to_clipboard(x, y),
    )
    copy_button.pack(pady=20)

    canvas = tk.Canvas(window, width=600, height=600)
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    # Open the image using PIL
    img = Image.open(image_path)

    # Create an ImageTk object from the PIL image
    photo = ImageTk.PhotoImage(img)

    # Display the image on the canvas at the original size
    canvas.create_image(0, 0, anchor=tk.NW, image=photo)

    # Add scroll bars to the canvas
    v_scrollbar = tk.Scrollbar(window, orient=tk.VERTICAL, command=canvas.yview)
    v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    canvas.configure(yscrollcommand=v_scrollbar.set)

    h_scrollbar = tk.Scrollbar(window, orient=tk.HORIZONTAL, command=canvas.xview)
    h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
    canvas.configure(xscrollcommand=h_scrollbar.set)

    # Set the scrollable region to the image size
    canvas.config(scrollregion=canvas.bbox(tk.ALL))

    window.mainloop()


def copy_to_clipboard(root_window, data):
    root_window.clipboard_clear()  # Clear the clipboard contents
    root_window.clipboard_append(data)  # Append the number to the clipboard


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Random Image and trn for rv")
    root.geometry("400x200")

    trn = make_target_number()
    # copy image path to clipboard
    copy_button = tk.Button(
        root,
        text="Copy Target Reference Number to clipboard",
        command=lambda x=root, y=trn: copy_to_clipboard(x, y),
    )
    copy_button.pack(pady=20)

    label_text = f"Target Reference Number {trn}"
    label = tk.Label(root, text=label_text)
    label.pack()

    select_button = tk.Button(
        root, text="Select Random Image", command=select_random_image
    )
    select_button.pack(pady=20)

    root.mainloop()
