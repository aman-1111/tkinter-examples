import tkinter as tk

root = tk.Tk()
root.title("Simple GUI")
root.geometry("400x300")

# Add a label
label = tk.Label(root, text="Enter your name:")
label.pack()

# Add a text entry field
entry = tk.Entry(root)
entry.pack()

# Function for button click
def say_hello():
    name = entry.get()
    label.config(text=f"Hello, {name}!")

# Add a button
button = tk.Button(root, text="Click Me", command=say_hello)
button.pack()

root.mainloop()
