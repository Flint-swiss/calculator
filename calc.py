import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#d4d4d2"
color_black = "#000000"
color_dark_gray = "#505050"
color_orange = "#ff9500"
color_white = "#ffffff"

# window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(
    frame, text="0", font=("Arial", 45),
    bg=color_black, fg=color_white, anchor="e"
)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None


def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None
    label["text"] = "0"


def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_click(value):
    global A, B, operator

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]

                NumA = float(A)
                NumB = float(B)

                try:
                    if operator == "+":
                        result = NumA + NumB
                    elif operator == "-":
                        result = NumA - NumB
                    elif operator == "×":
                        result = NumA * NumB
                    elif operator == "÷":
                        result = NumA / NumB

                    label["text"] = remove_zero_decimal(result)
                    A = label["text"]
                    operator = None

                except ZeroDivisionError:
                    label["text"] = "Error"
                    clear_all()

        else:  # + - × ÷
            if operator is None:
                A = label["text"]
                operator = value
                label["text"] = "0"

    elif value in top_symbols:
        if value == "AC":
            clear_all()

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    else:  # digits or .
        if value == ".":
            if "." not in label["text"]:
                label["text"] += "."
        else:
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value


# create buttons
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]

        button = tkinter.Button(
            frame, text=value, font=("Arial", 30),
            width=column_count - 1, height=1,
            command=lambda value=value: button_click(value)
        )

        if value in top_symbols:
            button.config(bg=color_light_gray, fg=color_black)
        elif value in right_symbols:
            button.config(bg=color_orange, fg=color_white)
        else:
            button.config(bg=color_dark_gray, fg=color_white)

        button.grid(row=row + 1, column=column)

frame.pack()

# center window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()