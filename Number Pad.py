from tkinter import *

window = Tk()
window.title("Visual Number Pad")
window.geometry("300x400")
window.config(bg="#f7e6ff") 
num = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["", "0", ""]
]


for i in range(4):
    window.columnconfigure(i, weight=1)
    window.rowconfigure(i, weight=1)

for i in range(4):
    for j in range(3):
        frame = Frame(window, relief="groove", borderwidth=2, bg="#fff0fa")  
        frame.grid(row=i, column=j, padx=5, pady=5)
        
        label = Label(
            frame,
            text=num[i][j],
            font=("Arial", 18, "bold"),
            fg="#2e003e",     
            bg="#ffc8dd",
            width=4,
            height=2
        )
        label.pack(padx=2, pady=2)

window.mainloop()