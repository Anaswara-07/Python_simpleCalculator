# fancy_gui_calculator.py
import tkinter as tk
from math import sqrt

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")
    elif text == "C":
        screen.set("")
    elif text == "√":
        try:
            result = str(sqrt(float(screen.get())))
            screen.set(result)
        except:
            screen.set("Error")
    else:
        screen.set(screen.get() + text)

def key_press(event):
    key = event.char
    if key in '0123456789+-*/.%':
        screen.set(screen.get() + key)
    elif key.lower() == 'c':  # Clear
        screen.set("")
    elif event.keysym == 'Return':  # Enter key
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")


root = tk.Tk()
root.title("Fancy Python Calculator")
root.geometry("450x600")

screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 24", bd=10, relief=tk.RIDGE, justify='right')
entry.pack(fill='both', ipadx=8, pady=10, padx=10)

buttons = [
    ['7','8','9','/','C'],
    ['4','5','6','*','√'],
    ['1','2','3','-','**'],
    ['0','.','=','+','%']
]

colors = [
    ['lightblue','lightblue','lightblue','orange','red'],
    ['lightblue','lightblue','lightblue','orange','pink'],
    ['lightblue','lightblue','lightblue','orange','pink'],
    ['lightblue','lightcyan','blue','orange','pink']
]

for i, row in enumerate(buttons):
    frame = tk.Frame(root)
    frame.pack(expand=True, fill='both')
    for j, btn_text in enumerate(row):
        btn = tk.Button(frame, text=btn_text, font="Arial 18", relief=tk.RAISED, bg=colors[i][j])
        btn.pack(side='left', expand=True, fill='both')
        btn.bind("<Button-1>", click)

root.bind("<Key>", key_press)

root.mainloop()
