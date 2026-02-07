from tkinter import *

window = Tk()
window.title("Product")
window.geometry("600x300")
window.configure(bg="#EBA5A5")

lbl = Label(text="Hello!", fg="white", bg="#4B0D1B", height=1, width=300)
numlbl1 = Label(text="Enter first number", fg="white", bg="#6A162A", height=1, width=300)
numentery1 = Entry()
numlbl2 = Label(text="Enter second number", fg="white", bg="#6A162A", height=1, width=300)
numentery2 = Entry()

def display():
    textbx.delete(1.0, END)   # clear previous text
    
    num1 = int(numentery1.get())
    num2 = int(numentery2.get())
    
    product = num1 * num2

    
    greet = f"The product of {num1} and {num2} is: {product}\n"
    
    
    textbx.insert(END, greet)
   

textbx = Text(height=3)
btn = Button(text="Begin", command=display, height=1, bg="#480616", fg="white")

lbl.pack()
numlbl1.pack()
numentery1.pack()
numlbl2.pack()
numentery2.pack()
btn.pack()
textbx.pack()
window.mainloop()