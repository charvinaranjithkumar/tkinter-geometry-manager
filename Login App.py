from tkinter import *

window = Tk()
window.title("Login App")
window.geometry("380x500")
window.config(bg="#f2e9ff")  
title = Label(window, text="Create Account ",
              font=("Comic Sans MS", 18, "bold"),
              bg="#f2e9ff", fg="#7a0099")
title.place(x=90, y=10)

frame = Frame(window, height=260, width=330, bg="#ffe6fa",
              highlightbackground="#d8b4ff", highlightthickness=3)
frame.place(x=25, y=60)

a = Label(frame, text="Full Name :", font=("Century Gothic", 11, "bold"),
          bg="#ffe6fa", fg="#660066")
a.place(x=20, y=20)
name_entry = Entry(frame, width=28, relief="ridge", bd=2)
name_entry.place(x=120, y=22)

b = Label(frame, text="Email ID :", font=("Century Gothic", 11, "bold"),
          bg="#ffe6fa", fg="#660066")
b.place(x=20, y=80)
email_entry = Entry(frame, width=28, relief="ridge", bd=2)
email_entry.place(x=120, y=82)

c = Label(frame, text="Password :", font=("Century Gothic", 11, "bold"),
          bg="#ffe6fa", fg="#660066")
c.place(x=20, y=140)
password_entry = Entry(frame, show="*", width=28, relief="ridge", bd=2)
password_entry.place(x=120, y=142)

textbox = Text(window, bg="#fff0fa", fg="#2e003e",
               height=4, width=40,
               relief="solid", borderwidth=3,
               font=("Century Gothic", 10))
textbox.place(x=25, y=370)

def display():
    textbox.delete("1.0", END)
    name = name_entry.get()
    greet = f"Hey {name}! 🌟\n"
    message = "\n✅ Your account has been created successfully!"
    textbox.insert(END, greet + message)

btn = Button(window, text="Create Account",
             command=display,
             bg="#ffbde6", fg="#4a004f",
             font=("Comic Sans MS", 12, "bold"),
             width=20, relief="raised", borderwidth=4,
             activebackground="#ff9ad5", activeforeground="#4a004f",
             cursor="hand2")
btn.place(x=95, y=330)


window.mainloop()

