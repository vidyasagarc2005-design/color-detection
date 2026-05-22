import os
import sys
import tkinter as tk
from tkinter import messagebox
import pandas as pd
from PIL import Image, ImageTk

# Get the directory where this script is located (handles any working directory)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Load color dataset
csv_file = os.path.join(SCRIPT_DIR, 'colors.csv')
index = ['color', 'color_names', 'hex', 'r', 'g', 'b']

data = pd.DataFrame()  # Initialize empty; will load after Tk root exists


def load_color_data():
    """Load color CSV data, show error dialog if missing."""
    global data
    if os.path.exists(csv_file):
        data = pd.read_csv(csv_file, names=index, header=None)
    else:
        messagebox.showerror("Error", f"Missing '{csv_file}' in your folder!")
        sys.exit(1)


def get_color_name(r, g, b):
    """Find the closest matching color name from the dataset."""
    mini = 10000
    cname = "Unknown Color"
    for n in range(len(data)):
        d = (abs(r - int(data.loc[n, 'r']))
             + abs(g - int(data.loc[n, 'g']))
             + abs(b - int(data.loc[n, 'b'])))
        if d <= mini:
            mini = d
            cname = data.loc[n, 'color_names']
    return cname


class ColorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎨 AI Color Detection Dashboard")
        self.root.geometry("600x650")
        self.root.configure(bg="#f4f7f6")

        # Title label
        title_lbl = tk.Label(root, text="🖌️ Click Anywhere on the Image to Detect Color",
                             font=("Arial", 14, "bold"), bg="#f4f7f6", fg="#333")
        title_lbl.pack(pady=10)

        # Result display frame
        self.result_frame = tk.Frame(root, height=50, bg="#fff", relief="ridge", bd=2)
        self.result_frame.pack(fill="x", padx=20, pady=5)
        self.result_frame.pack_propagate(False)

        self.result_lbl = tk.Label(self.result_frame, text="Double-click on the image below...",
                                   font=("Arial", 11, "bold"), bg="#fff", fg="#666")
        self.result_lbl.pack(pady=12)

        # Load and display color spectrum image
        image_path = os.path.join(SCRIPT_DIR, 'color_spectrum.jpg')
        if os.path.exists(image_path):
            self.original_img = Image.open(image_path).convert("RGB")
            self.resized_img = self.original_img.resize((500, 500))
            self.tk_img = ImageTk.PhotoImage(self.resized_img)

            self.canvas = tk.Canvas(root, width=500, height=500, cursor="cross")
            self.canvas.pack(pady=10)
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_img)

            # Bind double-click event
            self.canvas.bind("<Double-Button-1>", self.on_image_click)
        else:
            error_lbl = tk.Label(root,
                                 text=f"⚠️ Error: 'color_spectrum.jpg' not found.\nPlace your image in:\n{SCRIPT_DIR}",
                                 font=("Arial", 12), fg="red", bg="#f4f7f6")
            error_lbl.pack(pady=100)

    def on_image_click(self, event):
        """Handle double-click on the image to detect the color at that pixel."""
        x, y = event.x, event.y

        try:
            r, g, b = self.resized_img.getpixel((x, y))

            color_text_name = get_color_name(r, g, b)
            hex_color = f'#{r:02x}{g:02x}{b:02x}'

            # Update result display with detected color
            self.result_frame.configure(bg=hex_color)
            self.result_lbl.configure(bg=hex_color)

            # Use dark text on light backgrounds, white text on dark backgrounds
            if (r + g + b) >= 600:
                self.result_lbl.configure(fg="#000000")
            else:
                self.result_lbl.configure(fg="#ffffff")

            self.result_lbl.config(text=f"{color_text_name} | R={r} G={g} B={b} | {hex_color}")

        except Exception as e:
            self.result_lbl.config(text=f"Error detecting color: {e}")


if __name__ == "__main__":
    window = tk.Tk()
    load_color_data()  # Load CSV after Tk root exists (so messagebox works)
    app = ColorApp(window)
    window.mainloop()