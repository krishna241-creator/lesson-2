from tkinter import*

root = Tk()
root.geometry('400x300')

frame = Frame(master = root, width= 360, height= 200, bg= 'lightblue')
frame.pack(padx=20, pady=20)

lbl1 = Label(frame, text= 'user-name', bg = 'lightblue', fg = 'white', width = 12)
lbl2 = Label(frame, text= 'email', bg = 'lightblue', fg = 'white', width = 12)
lbl3 = Label(frame, text= 'password', bg = 'lightblue', fg = 'white', width = 12)\

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame, show= '*')

def display():
    name = name_entry.get()
    greet = "hello " + name
    message = "\n congratulations, you have successfully registered!"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(bg= 'grey', fg = 'black')
btn = Button(text = "register", command= display, bg= 'red', fg='white')

frame.place(x=20, y = 0)
lbl1.place(x=20,y=20)
name_entry.place(x=150,y=20)
lbl2.place(x=20,y=50)
email_entry.place(x=150,y=50)
lbl3.place(x=20,y=80)
password_entry.place(x=150,y=80)
btn.place(x=150,y=120)
textbox.place(x=20,y=160)

root.mainloop()