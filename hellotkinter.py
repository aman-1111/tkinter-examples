import tkinter as tk 
root = tk.Tk()
root.title("My GUI")
root.geometry("300x200")
label = tk.Label(root, text="Hello, world!")    
label.pack(pady=20)
root.mainloop()