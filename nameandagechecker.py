import tkinter as tk 
root = tk.Tk()
root.title("i don't know")
root.geometry("500x500")
label=tk.Label(root,text="enter your name")
label.place(x=200,y=300)
entry=tk.Entry(root)
entry.place(x=350,y=50)
def name_check():
    name=entry.get()
    length=len(name)
    if length==12:
        label2=tk.Label(root,text="your name is too long")
        label2.pack()
    else:
        label3=tk.Label(root,text="not so long")
        label3.pack()
button= tk.Button(root,text="click me",command=name_check)
button.place(x=300,y=200)
label1=tk.Label(root,text="enter your age")
label1.pack()
entry1=tk.Entry(root)
entry1.pack()

def age_check():
    age=entry1.get()
    age=int(age)
    if age>=18:
         label4=tk.Label(root,text="you are an adult")
         label4.pack()
    else:
        label5=tk.Label(root,text="you are a child bro")
        label5.pack()

button1=tk.Button(root,text="click me",command=age_check)
button1.pack()
root.mainloop()    

