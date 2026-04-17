import tkinter as tk

window=tk.Tk()
window.geometry("500x500")
window.title("Projeto1")

label=tk.Label(window, text="Hello World", font=('Arial',18))
label.pack(padx=20, pady=20)

textbox=tk.Text(window, height=3, font=('Arial',16))
textbox.pack(padx=10)

myentry=tk.Entry(window)
myentry.pack(padx=20,pady=20)

button=tk.Button(window, height=1, width=6, text="Button", font=('Ariel',16))
button.pack()


window.mainloop()