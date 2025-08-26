import tkinter as tk
root = tk.Tk()
root.title("my first gui")
label=tk.Label(root,text="hello mr.")
label.pack()
entry=tk.Entry(root)
entry.pack()
def say_hello():
    name=entry.get()
    label.config(text=f'hello ,{name}')
button=tk.Button(root,text="click me",command=say_hello)
button.pack()
root.geometry("500x500")
root.mainloop()