import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    current_text = entry_var.get()
    
    if text == "=":
        try:
            result = str(eval(current_text))
            entry_var.set(result)
        except:
            entry_var.set("Error")
    elif text == "C":
        entry_var.set("")
    else:
        entry_var.set(current_text + text)

root = tk.Tk()
root.title("Simple Calculator")

# Configure grid
for i in range(5):
    root.columnconfigure(i, weight=1)
for i in range(6):
    root.rowconfigure(i, weight=1)

entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, font=("Helvetica", 24), justify="right", bg="black", fg="white", state="readonly", readonlybackground="black")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+",
    "C"
]

row = 1
col = 0
for btn_text in buttons:
    btn = tk.Button(root, text=btn_text, font=("Helvetica", 20), relief="raised", bd=2)
    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
    btn.bind("<Button-1>", click)

    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()
