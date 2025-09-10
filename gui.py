from tkinter import *

root = Tk()

# Window
root.geometry("500x500")

# Title
root.title("Simple GUI")

# Text
l = Label(root, text = "Test GUI using Tkinter")
l.config(font=("Helvetica", 12))

# Lines
canvas = Canvas(root, width=400, height=400, bg="white")
canvas.create_line(50, 50, 350, 350, fill="blue", width=2)
canvas.create_line(50, 350, 350, 50, fill="red", width=2)

# Checkbox
var1 = IntVar()
var2 = IntVar()
checkbox = Checkbutton(root, text='I am a checkbox option',variable=var1, onvalue=1, offvalue=0)

# Radio Button
def clicked():
    radLabel.config(text=f'You chose option {radVar.get()}')

radLabel = Label(root, text = "No selection", font=("Helvetica", 12))
radVar = IntVar()
radio1 = Radiobutton(root, text="Option 1", variable=radVar, value=1, command = clicked)
radio2 = Radiobutton(root, text="Option 2", variable=radVar, value=2, command = clicked)  # Default Selection

# Rendering
l.pack()
canvas.pack()
checkbox.pack()
radio1.pack()
radio2.pack()
radLabel.pack()

mainloop()
