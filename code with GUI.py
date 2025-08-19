import tkinter as tk
import sympy
from sympy import pi, E, sqrt, log, factorial, Abs, sin, cos, tan, cot, sec, csc, sinh, cosh, tanh, coth, sech, csch

class SymPyCalculatorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Advanced SymPy Calculator")

        self.menubar = tk.Menu(master)
        master.config(menu=self.menubar)

        self.main_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Main", menu=self.main_menu)
        self.main_menu.add_command(label="Calculator", command=self.show_calculator_page)
        self.main_menu.add_separator()
        self.main_menu.add_command(label="Exit", command=master.quit)

        self.calculator_frame = tk.Frame(master)
        self.calculator_frame.pack(fill="both", expand=True)

        self.expression_label = tk.Label(self.calculator_frame, text="Enter Expression:")
        self.expression_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")

        self.expression_entry = tk.Entry(self.calculator_frame, width=50)
        self.expression_entry.grid(row=0, column=1, columnspan=3, padx=5, pady=5, sticky="ew")
        self.expression_entry.bind("<Return>", self.calculate_from_enter)

        self.calculate_button = tk.Button(self.calculator_frame, text="Calculate", command=self.calculate)
        self.calculate_button.grid(row=1, column=0, columnspan=4, pady=10)

        self.result_label = tk.Label(self.calculator_frame, text="Result:")
        self.result_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")

        self.result_display = tk.Label(self.calculator_frame, text="", fg="blue", wraplength=400, justify="left")
        self.result_display.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky="ew")

        self.error_display = tk.Label(self.calculator_frame, text="", fg="red", wraplength=400, justify="left")
        self.error_display.grid(row=3, column=0, columnspan=4, padx=5, pady=5, sticky="ew")

        self.num_ops_frame = tk.LabelFrame(self.calculator_frame, text="Numbers and Operators")
        self.num_ops_frame.grid(row=5, column=0, columnspan=4, padx=5, pady=10, sticky="ew")

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2),
            ("0", 3, 0), (".", 3, 1), ("(", 3, 2), (")", 3, 3)
        ]

        for (text, row, col) in buttons:
            button = tk.Button(self.num_ops_frame, text=text, command=lambda t=text: self.insert_text(t))
            button.grid(row=row, column=col, padx=5, pady=5, sticky="ew")

        ops = ["+", "-", "*", "/", "//", "%", "**"]
        op_row = 0
        op_col = 4
        for op_text in ops:
            button = tk.Button(self.num_ops_frame, text=op_text, command=lambda t=op_text: self.insert_text(t))
            button.grid(row=op_row, column=op_col, padx=5, pady=5, sticky="ew")
            op_row += 1

        self.clear_button = tk.Button(self.num_ops_frame, text="Clear", command=self.clear_entry)
        self.clear_button.grid(row=op_row, column=op_col, padx=5, pady=5, sticky="ew")

        self.operations_frame = tk.LabelFrame(self.calculator_frame, text="SymPy Operations")
        self.operations_frame.grid(row=4, column=0, columnspan=4, padx=5, pady=10, sticky="ew")

        self.valid_operations = {
            "pi": pi,
            "e": E,
            "sqrt": sqrt,
            "log": log,
            "factorial": factorial,
            "abs": Abs,
            "sin": sin, "cos": cos, "tan": tan, "cot": cot, "sec": sec, "csc": csc,
            "sinh": sinh, "cosh": cosh, "tanh": tanh, "coth": coth, "sech": sech, "csch": csch
        }

        button_row = 0
        button_col = 0
        for op_text in ["pi", "e", "sqrt", "log", "factorial", "abs"]:
            button = tk.Button(self.operations_frame, text=op_text, command=lambda t=op_text: self.insert_operation(t))
            button.grid(row=button_row, column=button_col, padx=5, pady=5, sticky="ew")
            button_col += 1
            if button_col > 3:
                button_col = 0
                button_row += 1

        self.trig_button = tk.Button(self.operations_frame, text="Trigonometric Functions", command=self.toggle_trig_functions)
        self.trig_button.grid(row=button_row + 1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        self.hyper_button = tk.Button(self.operations_frame, text="Hyperbolic Functions", command=self.toggle_hyper_functions)
        self.hyper_button.grid(row=button_row + 1, column=2, columnspan=2, padx=5, pady=5, sticky="ew")

        self.trig_frame = tk.LabelFrame(self.calculator_frame, text="Trigonometric Functions")
        self.hyper_frame = tk.LabelFrame(self.calculator_frame, text="Hyperbolic Functions")

        self.create_function_buttons(self.trig_frame, ["sin", "cos", "tan", "cot", "sec", "csc"])
        self.create_function_buttons(self.hyper_frame, ["sinh", "cosh", "tanh", "coth", "sech", "csch"])

        self.trig_visible = False
        self.hyper_visible = False

    def show_calculator_page(self):
        self.calculator_frame.pack(fill="both", expand=True)

    def create_function_buttons(self, frame, functions_list):
        button_row = 0
        button_col = 0
        for func_text in functions_list:
            button = tk.Button(frame, text=func_text, command=lambda t=func_text: self.insert_operation(t))
            button.grid(row=button_row, column=button_col, padx=5, pady=5, sticky="ew")
            button_col += 1
            if button_col > 3:
                button_col = 0
                button_row += 1

    def toggle_trig_functions(self):
        if self.trig_visible:
            self.trig_frame.grid_forget()
            self.trig_visible = False
        else:
            self.trig_frame.grid(row=6, column=0, columnspan=4, padx=5, pady=10, sticky="ew")
            self.trig_visible = True
            if self.hyper_visible:
                self.hyper_frame.grid_forget()
                self.hyper_visible = False

    def toggle_hyper_functions(self):
        if self.hyper_visible:
            self.hyper_frame.grid_forget()
            self.hyper_visible = False
        else:
            self.hyper_frame.grid(row=6, column=0, columnspan=4, padx=5, pady=10, sticky="ew")
            self.hyper_visible = True
            if self.trig_visible:
                self.trig_frame.grid_forget()
                self.trig_visible = False

    def insert_text(self, text):
        self.expression_entry.insert(tk.INSERT, text)
        self.expression_entry.focus_set()

    def insert_operation(self, op_text):
        if op_text in self.valid_operations:
            self.expression_entry.insert(tk.INSERT, f"{op_text}()")
            self.expression_entry.icursor(self.expression_entry.index(tk.INSERT) - 1)
        else:
            self.expression_entry.insert(tk.INSERT, op_text)
        self.expression_entry.focus_set()

    def clear_entry(self):
        self.expression_entry.delete(0, tk.END)
        self.result_display.config(text="")
        self.error_display.config(text="")
        self.expression_entry.focus_set()

    def calculate_from_enter(self, event):
        self.calculate()

    def calculate(self):
        self.result_display.config(text="")
        self.error_display.config(text="")
        expression_str = self.expression_entry.get()
        if not expression_str:
            self.error_display.config(text="Error: Please enter an expression.")
            return
        try:
            result = sympy.sympify(expression_str, locals=self.valid_operations)
            value = result.evalf()
            try:
                if float(value) == int(value):
                    self.result_display.config(text=str(int(value)))
                else:
                    self.result_display.config(text=str(value))
            except:
                self.result_display.config(text=str(value))
        except Exception as e:
            self.error_display.config(text=f"Error: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SymPyCalculatorGUI(root)
    root.mainloop()