
import tkinter as tk


# ---------------- Main Window ----------------

root = tk.Tk()
root.title("Kabir's Python Calculator")
root.geometry("350x480")
root.resizable(True, True)
root.configure(bg="#252525")


# ---------------- Calculator Logic ----------------

expression = ""


def press(value):
    global expression

    expression += str(value)
    display_var.set(expression)


def clear():
    global expression

    expression = ""
    display_var.set("")


def backspace():
    global expression

    expression = expression[:-1]
    display_var.set(expression)


def calculate():
    global expression

    try:
        # Evaluate the mathematical expression
        result = eval(expression)

        # Display integer results without .0
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        expression = str(result)
        display_var.set(expression)

    except ZeroDivisionError:
        display_var.set("Cannot divide by zero")
        expression = ""

    except Exception:
        display_var.set("Invalid Expression")
        expression = ""


# ---------------- Display Screen ----------------

display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 25),
    bg="#333333",
    fg="black",
    justify="right",
    bd=0,
    insertbackground="white"
)

display.pack(
    fill="both",
    padx=15,
    pady=20,
    ipady=15
)

# Prevent direct typing in the display
display.configure(state="readonly")


# ---------------- Buttons ----------------

button_frame = tk.Frame(root, bg="#252525")
button_frame.pack(expand=True, fill="both", padx=10, pady=5)


buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=",]
]


def create_button(text, row, column, columnspan=1):
    if text == "=":
        command = calculate
        color = "#FF9500"
    elif text == "C":
        command = clear
        color = "#D9534F"
    elif text == "⌫":
        command = backspace
        color = "#555555"
    else:
        command = lambda: press(text)
        color = "#444444" if text not in "+-*/%" else "#666666"

    button = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 18, "bold"),
        bg=color,
        fg="white",
        activebackground="#888888",
        activeforeground="white",
        bd=0,
        command=command
    )

    button.grid(
        row=row,
        column=column,
        columnspan=columnspan,
        sticky="nsew",
        padx=5,
        pady=5
    )


for row_index, row_values in enumerate(buttons):
    for column_index, value in enumerate(row_values):

        # Make the zero button wider
        if value == "0":
            create_button(value, row_index, column_index, 2)

        # Skip the next column because zero occupies two columns
        elif row_index == 4 and value == ".":
            create_button(value, row_index, 2)

        elif row_index == 4 and value == "=":
            create_button(value, row_index, 3)

        elif row_index != 4:
            create_button(value, row_index, column_index)


# Configure equal button sizes
for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)


# ---------------- Keyboard Support ----------------

def keyboard_input(event):
    key = event.char

    if key in "0123456789.+-*/%":
        press(key)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        backspace()

    elif event.keysym == "Escape":
        clear()


root.bind("<Key>", keyboard_input)


# ---------------- Run Application ----------------

root.mainloop()
