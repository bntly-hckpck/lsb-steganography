import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from encoder import encode_message
from decoder import decode_message

# main window
root = tk.Tk()
root.title("lsb-steganography")
window_width = 900
window_height = 540
root.resizable(False, False)

# screen dimensions & center points
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_center = int(screen_width/2 - window_width / 2)
y_center = int(screen_height/2 - window_height / 2)
root.geometry(f'{window_width}x{window_height}+{x_center}+{y_center}') # centering main window

# tabs
tabs = ttk.Notebook(root)
encoding_tab = ttk.Frame(tabs)
decoding_tab = ttk.Frame(tabs)
tabs.add(encoding_tab, text ='encoder')
tabs.add(decoding_tab, text ='decoder')
tabs.pack(expand = 1, fill ="both")

# file paths and secret message
input_path = tk.StringVar(value="no input path selected yet")
output_path = tk.StringVar(value="no output path selected yet")
secret_message = tk.Text(encoding_tab, height=6)

# image choosing
def image_input():
    filepath = filedialog.askopenfilename(title="choose image to encode", filetypes=[("PNG files", "*.png")])
    input_path.set(filepath)

# image saving
def image_output():
    filepath = filedialog.asksaveasfilename(title="save encoded image as", filetypes=[("PNG files", "*.png")])
    output_path.set(filepath)

# image encoding
def image_encoding():
    inp = input_path.get() # input file
    msg = secret_message.get("1.0", tk.END).strip() # secret message
    out = output_path.get() # output file

    if not inp or not msg or not out: # if missing info, error
        messagebox.showerror("error", "you must insert an input, a secret message, and an output")
        return
    else: # else, encoder does its job
        encode_message(inp, msg, out)
        messagebox.showinfo("success", "encoding completed")

# ENCODER
# input elements
tk.Label(encoding_tab, text="selected file:").pack(pady=(30,9))
tk.Label(encoding_tab, textvariable=input_path).pack(pady=(0,9))
tk.Button(encoding_tab, text="select input", command=image_input).pack()

# secret message elements
tk.Label(encoding_tab, text="write your secret message:").pack(pady=(18,9))
secret_message.pack()

# output elements
tk.Label(encoding_tab, text="selected output:").pack(pady=(18,9))
tk.Label(encoding_tab, textvariable=output_path).pack(pady=(0,9))
tk.Button(encoding_tab, text="select output", command=image_output).pack()

# encoding elements
tk.Button(encoding_tab, text="hide secret message", command=image_encoding).pack(pady=(30, 9))

# DECODER

# running app
root.mainloop()
