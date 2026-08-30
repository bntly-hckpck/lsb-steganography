import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
from encoder import encode_message, capacity_calc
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
capacity = tk.StringVar(value="no image selected yet")
secret_message = tk.Text(encoding_tab, height=6)
decoded_message = tk.Text(decoding_tab, height=6)

# image choosing
def image_input(window_title=""):
    filepath = filedialog.askopenfilename(title=window_title, filetypes=[("PNG files", "*.png")])
    input_path.set(filepath)

    if filepath:
        try:
            max_chars = capacity_calc(filepath) # calculating max image char capacity
            capacity.set(f"{max_chars} chars")
        except Exception: # error catching
            capacity.set("error: could not read capacity") # display this in label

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
        return # exit function

    try: # try executing code
        max_chars = capacity_calc(inp) # calculate max char capacity of image
        if len(msg) > max_chars: # if secret message length > image capacity
            messagebox.showerror("error", f"message too long, maximum: {max_chars} chars; yours is: {len(msg)} chars") # error, specifying capacity and current chars
            return
    except Exception as e: # error catching
        messagebox.showerror("error", f"couldn't calculate capacity, try again: {str(e)}") # if error, show it
        return
    
    encode_message(inp, msg, out) # encode if all goes well
    messagebox.showinfo("success", "encoding completed") # success popup
    secret_message.delete("1.0", tk.END) # clean textbox

# image decoding
def image_decoding():
    inp = input_path.get() # input file
    if not inp: # if missing input file, error
        messagebox.showerror("error", "input image not found")
        return

    try:
        secret_message = decode_message(inp) # decode hidden message from image
        secret_message = secret_message.rstrip('\x00') # cut terminator from result
        if secret_message == "": # if resulting string empty, error
            messagebox.showerror("error", "no hidden message detected in this image")
        else: # else, clean textbox and insert secret message
            decoded_message.delete("1.0", tk.END)
            decoded_message.insert(tk.END, secret_message)
            messagebox.showinfo("success", "decoding completed")
    except FileNotFoundError: # error if file not found
        messagebox.showerror("error", "input image not found")
        decoded_message.delete("1.0", tk.END) 
    except Exception as e: # other unexpected errors
        messagebox.showerror("error", f"decoding failed: {str(e)}")
        decoded_message.delete("1.0", tk.END)

# ENCODER
# input elements
tk.Label(encoding_tab, text="selected file:").pack(pady=(30,0))
tk.Label(encoding_tab, textvariable=input_path).pack(pady=(0,9))
tk.Button(encoding_tab, text="select input", command=lambda: image_input("choose image to encode")).pack()
tk.Label(encoding_tab, text="max capacity:").pack(pady=(18, 0))
tk.Label(encoding_tab, textvariable=capacity).pack(pady=(0,9))

# secret message elements
tk.Label(encoding_tab, text="write your secret message:").pack(pady=(18,9))
secret_message.pack()

# output elements
tk.Label(encoding_tab, text="selected output:").pack(pady=(18,0))
tk.Label(encoding_tab, textvariable=output_path).pack(pady=(0,9))
tk.Button(encoding_tab, text="select output", command=image_output).pack()

# encoding elements
tk.Button(encoding_tab, text="hide secret message", command=image_encoding).pack(pady=(30, 9))

# DECODER
# input elements
tk.Label(decoding_tab, text="selected file:").pack(pady=(30,0))
tk.Label(decoding_tab, textvariable=input_path).pack(pady=(0,9))
tk.Button(decoding_tab, text="select input", command=lambda: image_input("choose image to decode")).pack()

# output elements
tk.Label(decoding_tab, text="decoded message will appear here:").pack(pady=(30, 9))
decoded_message.pack()

# decoding elements
tk.Button(decoding_tab, text="decode secret message", command=image_decoding).pack(pady=(30, 9))

# running app
root.mainloop()
