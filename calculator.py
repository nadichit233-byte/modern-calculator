import tkinter as tk

history_list = []

# ================= FUNCTIONS =================

def click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + str(value))

def clear():
    display.delete(0, tk.END)

def delete():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        expression = display.get()

        # Handle percentage
        expression = expression.replace("%", "/100")

        result = eval(expression)

        history_list.append(f"{display.get()} = {result}")

        display.delete(0, tk.END)

        if isinstance(result, float):
            result = round(result, 10)

        display.insert(0, f"{result:,}")

    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

def show_history():
    history_window = tk.Toplevel(window)
    history_window.title("History")
    history_window.geometry("320x450")
    history_window.configure(bg="#1e1e2f")
    history_window.resizable(False, False)

    title = tk.Label(
        history_window,
        text="Calculation History",
        bg="#1e1e2f",
        fg="white",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=10)

    listbox = tk.Listbox(
        history_window,
        bg="#2b2b3d",
        fg="white",
        font=("Arial", 12),
        bd=0,
        highlightthickness=0
    )
    listbox.pack(fill="both", expand=True, padx=10, pady=10)

    for item in history_list:
        listbox.insert(tk.END, item)

    def clear_history():
        history_list.clear()
        listbox.delete(0, tk.END)

    clear_btn = tk.Button(
        history_window,
        text="Clear History",
        bg="#ff3b30",
        fg="white",
        font=("Arial", 11, "bold"),
        bd=0,
        command=clear_history
    )
    clear_btn.pack(fill="x", padx=10, pady=10)

# ================= WINDOW =================

window = tk.Tk()
window.title("Modern Calculator")
window.geometry("360x520")
window.configure(bg="#1e1e2f")
window.resizable(False, False)

# ================= DISPLAY FRAME =================

# ================= DISPLAY =================

display = tk.Entry(
    window,
    font=("Arial", 24),
    bg="#2b2b3d",
    fg="white",
    justify="right",
    bd=0,
    relief="flat"
)
display.grid(
    row=0,
    column=0,
    columnspan=3,
    padx=(10, 5),
    pady=20,
    ipady=15,
    sticky="nsew"
)

# ================= HISTORY BUTTON =================

history_btn = tk.Button(
    window,
    text="⋮",
    font=("Arial", 24, "bold"),
    bg="#ff9500",
    fg="white",
    bd=0,
    command=show_history
)
history_btn.grid(
    row=0,
    column=3,
    padx=(0, 10),
    pady=20,
    sticky="nsew"
)

# ================= BUTTONS =================

btn_font = ("Arial", 18)

def create_btn(text, row, col, color="#2b2b3d", fg="white", cmd=None):
    btn = tk.Button(
        window,
        text=text,
        font=btn_font,
        bg=color,
        fg=fg,
        activebackground="#444",
        activeforeground="white",
        bd=0,
        relief="flat",
        command=cmd
    )
    btn.grid(
        row=row,
        column=col,
        padx=5,
        pady=5,
        sticky="nsew"
    )

buttons = [
    ["AC", "%", "⌫", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="]
]

for r, row in enumerate(buttons, start=1):
    for c, text in enumerate(row):

        if text == "=":
            cmd = calculate
            color = "#ff9500"

        elif text == "AC":
            cmd = clear
            color = "#ff3b30"

        elif text == "⌫":
            cmd = delete
            color = "#ff3b30"

        elif text in "+-*/":
            cmd = lambda t=text: click(t)
            color = "#3a3a55"

        else:
            cmd = lambda t=text: click(t)
            color = "#2b2b3d"

        create_btn(text, r, c, color=color, cmd=cmd)

# ================= GRID SETTINGS =================

for i in range(4):
    window.grid_columnconfigure(i, weight=1)

for i in range(6):
    window.grid_rowconfigure(i, weight=1)

window.mainloop()