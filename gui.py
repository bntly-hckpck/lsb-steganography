import tkinter as tk
from tkinter import filedialog, messagebox
from encoder import encode_message
from decoder import decode_message

# main window
root = tk.Tk()
root.title("lsb-steganography")
window_width = 900
window_height = 600
root.resizable(False, False)

# screen dimensions & center points
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_center = int(screen_width/2 - window_width / 2)
y_center = int(screen_height/2 - window_height / 2)
root.geometry(f'{window_width}x{window_height}+{x_center}+{y_center}') # centering main window

# file paths
input_path = tk.StringVar()
output_path = tk.StringVar()

# image choosing
def image_input():
    filepath = filedialog.askopenfilename(title="choose image to encode",filetypes=[("PNG files", "*.png")])
    input_path.set(filepath)

# image saving
def image_output():
    filepath = filedialog.asksaveasfilename(title="save encoded image as", defaultextension=".png")
    output_path.set(filepath)

# input elements
tk.Button(root, text="select input", command=image_input).pack(pady=(30,9))
tk.Label(root, text="selected file:").pack()
tk.Label(root, textvariable=input_path).pack()

# output elements
tk.Button(root, text="select output", command=image_output).pack(pady=(30,9))
tk.Label(root, text="selected output:").pack()
tk.Label(root, textvariable=output_path).pack()

# running app
root.mainloop()
