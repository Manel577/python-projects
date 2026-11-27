from tkinter import*
import tkinter as tk
from generatecode import generate_code
from readcode import readcode

root = Tk()
root.title("QRCODE")
 
entry = tk.Entry(root)
entry.pack()
btn = Button(root,text="Generate code",bg="blue",font="16",command=lambda : generate_code(entry.get()))
btn.pack()
btn2 = Button(root,text="Read code",bg="blue",font="16",command=readcode)
btn2.pack()
root.mainloop()