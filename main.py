from tkinter import *
from tkinter import font as tkfont

first_number = second_number = operator = None

# ---------- LOGIC (unchanged) ----------
def get_digit(digit):
    current = result_label["text"]
    new = current + str(digit)
    result_label.config(text=new)

def clear_result():
    result_label.config(text="")

def get_operator(op):
    global first_number, operator
    first_number = int(result_label["text"])
    operator = op
    result_label.config(text="")

def get_result():
    global first_number, second_number, operator
    second_number = int(result_label["text"])

    if operator == "+":
        result_label.config(text=str(first_number + second_number))
    elif operator == "-":
        result_label.config(text=str(first_number - second_number))
    elif operator == "*":
        result_label.config(text=str(first_number * second_number))
    elif operator == "/":
        if second_number != 0:
            result_label.config(text=str(round(first_number / second_number, 2)))
        else:
            result_label.config(text="Error")

# ---------- THEME: "Putty & Orange" (Braun-style desk calculator) ----------
BODY        = "#D8D3C5"   # warm putty casing
BODY_EDGE   = "#C4BEAE"
LCD_BG      = "#C9D1B0"   # greenish LCD
LCD_FG      = "#262A1E"
LCD_SHADOW  = "#A9B391"

NUM_BG,  NUM_HOVER,  NUM_PRESS  = "#F4F1E8", "#FFFFFF", "#E2DDCE"
NUM_FG = "#2A2A28"

OP_BG,   OP_HOVER,   OP_PRESS   = "#3B3B38", "#52524E", "#262624"
OP_FG = "#F4F1E8"

CLR_BG,  CLR_HOVER,  CLR_PRESS  = "#B9B3A3", "#C9C3B3", "#A39D8E"
CLR_FG = "#2A2A28"

EQ_BG,   EQ_HOVER,   EQ_PRESS   = "#E4572E", "#F06A42", "#C9461F"
EQ_FG = "#FFFFFF"

root = Tk()
root.title("Calculator")
root.resizable(0, 0)
root.configure(background=BODY)

# Pick the nicest font available on the machine
available = set(tkfont.families())
def pick(*names):
    for n in names:
        if n in available:
            return n
    return "TkDefaultFont"

UI_FONT      = pick("Poppins", "Segoe UI", "SF Pro Display", "Helvetica Neue", "Helvetica")
DISPLAY_FONT = pick("JetBrains Mono", "Consolas", "Menlo", "DejaVu Sans Mono", "Courier New")

# ---------- Reusable key ----------
def make_key(parent, text, command, bg, hover, press, fg, row, col, shown=None):
    holder = Frame(parent, width=68, height=58, bg=BODY)
    holder.grid(row=row, column=col, padx=4, pady=4)
    holder.pack_propagate(False)

    key = Label(holder, text=shown or text, font=(UI_FONT, 15, "bold"),
                bg=bg, fg=fg, cursor="hand2")
    key.pack(fill="both", expand=True)

    key.bind("<Enter>", lambda e: key.config(bg=hover))
    key.bind("<Leave>", lambda e: key.config(bg=bg))
    key.bind("<ButtonPress-1>", lambda e: key.config(bg=press))

    def release(e):
        inside = 0 <= e.x <= key.winfo_width() and 0 <= e.y <= key.winfo_height()
        key.config(bg=hover if inside else bg)
        if inside:
            command()
    key.bind("<ButtonRelease-1>", release)
    return key

# ---------- Header / brand ----------
header = Frame(root, bg=BODY)
header.pack(fill="x", padx=22, pady=(20, 0))
Label(header, text="CALC", font=(UI_FONT, 9, "bold"), bg=BODY, fg="#6F6A5C").pack(side="left")
Label(header, text="●", font=(UI_FONT, 9), bg=BODY, fg="#E4572E").pack(side="right")

# ---------- Display ----------
display_outer = Frame(root, bg=LCD_SHADOW)
display_outer.pack(fill="x", padx=22, pady=(10, 14))

display_inner = Frame(display_outer, bg=LCD_BG)
display_inner.pack(fill="x", padx=2, pady=(3, 2))

result_label = Label(display_inner, text="", font=(DISPLAY_FONT, 26, "bold"),
                     bg=LCD_BG, fg=LCD_FG, anchor="e", width=12, height=2)
result_label.pack(fill="x", padx=12, pady=6)

# ---------- Keypad ----------
pad = Frame(root, bg=BODY)
pad.pack(padx=18, pady=(0, 22))

def num(d, r, c):
    make_key(pad, str(d), lambda: get_digit(d), NUM_BG, NUM_HOVER, NUM_PRESS, NUM_FG, r, c)

def op(symbol, shown, r, c):
    make_key(pad, symbol, lambda: get_operator(symbol), OP_BG, OP_HOVER, OP_PRESS, OP_FG, r, c, shown)

num(7, 0, 0); num(8, 0, 1); num(9, 0, 2); op("+", "+", 0, 3)
num(4, 1, 0); num(5, 1, 1); num(6, 1, 2); op("-", "−", 1, 3)
num(1, 2, 0); num(2, 2, 1); num(3, 2, 2); op("*", "×", 2, 3)

make_key(pad, "C", clear_result, CLR_BG, CLR_HOVER, CLR_PRESS, CLR_FG, 3, 0)
num(0, 3, 1)
make_key(pad, "=", get_result, EQ_BG, EQ_HOVER, EQ_PRESS, EQ_FG, 3, 2)
op("/", "÷", 3, 3)

root.mainloop()