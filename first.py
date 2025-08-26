import tkinter as tk 
b=tk.Tk()
b.title("hi i am a first tkinter program")
label=tk.Label(b,text="tkinter",font=('arial',20))
label.pack(pady=10)
b.geometry("100x200")
b.mainloop()
