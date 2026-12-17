
import tkinter as tk
from tkinter import messagebox

from app.calculator import calculate
from app.history import HistoryManager
from app.memory import MemoryManager


class CalcPro:

    def __init__(self, root):
        self.root = root
        self.root.title("CalcPro - Standard Calculator")
        self.root.geometry("900x650")
        self.root.minsize(750, 550)
        self.root.configure(bg="#171923")

        self.expression = tk.StringVar()
        self.result = tk.StringVar(value="0")
        self.status = tk.StringVar(value="Ready")

        self.history = HistoryManager()
        self.memory = MemoryManager()

        self.last_result = 0
        self.just_calculated = False

        self.create_ui()
        self.bind_keyboard()

    def create_ui(self):

        header = tk.Frame(self.root, bg="#171923")
        header.pack(fill="x", padx=25, pady=15)

        tk.Label(
            header,
            text="CalcPro",
            font=("Segoe UI", 24, "bold"),
            fg="#ffffff",
            bg="#171923"
        ).pack(side="left")

        tk.Label(
            header,
            text="STANDARD CALCULATOR",
            font=("Segoe UI", 9),
            fg="#8b90a5",
            bg="#171923"
        ).pack(side="right", pady=12)

        main = tk.Frame(self.root, bg="#171923")
        main.pack(fill="both", expand=True, padx=20, pady=10)

        calculator_panel = tk.Frame(main, bg="#222636")
        calculator_panel.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        history_panel = tk.Frame(
            main,
            bg="#222636",
            width=235
        )
        history_panel.pack(side="right", fill="y")
        history_panel.pack_propagate(False)

        # Expression display

        display = tk.Frame(
            calculator_panel,
            bg="#222636"
        )
        display.pack(fill="x", padx=20, pady=(20, 10))

        tk.Label(
            display,
            textvariable=self.expression,
            font=("Segoe UI", 15),
            fg="#aeb5ca",
            bg="#222636",
            anchor="e"
        ).pack(fill="x", pady=8)

        tk.Label(
            display,
            textvariable=self.result,
            font=("Segoe UI", 34, "bold"),
            fg="#ffffff",
            bg="#222636",
            anchor="e"
        ).pack(fill="x", pady=(0, 15))

        tk.Label(
            display,
            textvariable=self.status,
            font=("Segoe UI", 9),
            fg="#8b90a5",
            bg="#222636",
            anchor="e"
        ).pack(fill="x")

        # Memory buttons

        memory_frame = tk.Frame(
            calculator_panel,
            bg="#222636"
        )
        memory_frame.pack(fill="x", padx=15, pady=10)

        memory_buttons = [
            ("MC", self.memory_clear),
            ("MR", self.memory_recall),
            ("M+", self.memory_add),
            ("M−", self.memory_subtract),
        ]

        for text, command in memory_buttons:
            self.create_button(
                memory_frame,
                text,
                command,
                "#343b50",
                "#ffffff",
                1
            )

        # Calculator keypad

        keypad = tk.Frame(
            calculator_panel,
            bg="#222636"
        )
        keypad.pack(fill="both", expand=True, padx=15, pady=10)

        buttons = [
            ["AC", "DEL", "(", ")"],
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["%", "0", ".", "+"],
            ["="]
        ]

        for row_index, row in enumerate(buttons):

            keypad.grid_rowconfigure(
                row_index,
                weight=1
            )

            for col_index in range(4):
                keypad.grid_columnconfigure(
                    col_index,
                    weight=1
                )

            for col_index, text in enumerate(row):

                if text == "=":
                    self.create_button(
                        keypad,
                        text,
                        self.calculate_result,
                        "#4779e8",
                        "#ffffff",
                        4
                    ).grid(
                        row=row_index,
                        column=0,
                        columnspan=4,
                        sticky="nsew",
                        padx=4,
                        pady=4
                    )

                else:
                    if text in ("AC", "DEL"):
                        bg = "#a94e58"
                    elif text in ("÷", "×", "−", "+", "%"):
                        bg = "#405b88"
                    else:
                        bg = "#343b50"

                    self.create_button(
                        keypad,
                        text,
                        lambda value=text: self.button_click(value),
                        bg,
                        "#ffffff",
                        3
                    ).grid(
                        row=row_index,
                        column=col_index,
                        sticky="nsew",
                        padx=4,
                        pady=4
                    )

        # History panel

        tk.Label(
            history_panel,
            text="Calculation History",
            font=("Segoe UI", 14, "bold"),
            fg="#ffffff",
            bg="#222636"
        ).pack(anchor="w", padx=15, pady=15)

        self.history_list = tk.Listbox(
            history_panel,
            bg="#171923",
            fg="#ffffff",
            font=("Segoe UI", 10),
            selectbackground="#4779e8",
            relief="flat",
            borderwidth=0,
            activestyle="none"
        )
        self.history_list.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=5
        )

        self.history_list.bind(
            "<<ListboxSelect>>",
            self.select_history
        )

        tk.Button(
            history_panel,
            text="Clear History",
            command=self.clear_history,
            bg="#a94e58",
            fg="#ffffff",
            font=("Segoe UI", 10),
            relief="flat",
            cursor="hand2"
        ).pack(fill="x", padx=12, pady=15)

    def create_button(
        self,
        parent,
        text,
        command,
        bg,
        fg,
        width
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground="#596987",
            activeforeground="#ffffff",
            font=("Segoe UI", 14, "bold"),
            relief="flat",
            bd=0,
            cursor="hand2",
            width=width
        )

    def button_click(self, value):

        if value == "AC":
            self.clear()
            return

        if value == "DEL":
            self.delete()
            return

        if self.just_calculated:
            if value in "0123456789.":
                self.expression.set("")
            self.just_calculated = False

        self.expression.set(
            self.expression.get() + value
        )

        self.status.set("Ready")

    def clear(self):
        self.expression.set("")
        self.result.set("0")
        self.status.set("Ready")
        self.just_calculated = False

    def delete(self):
        current = self.expression.get()
        self.expression.set(current[:-1])
        self.status.set("Ready")
        self.just_calculated = False

    def calculate_result(self):

        expression = self.expression.get().strip()

        if not expression:
            self.status.set("Enter an expression")
            return

        try:
            answer = calculate(expression)

            self.last_result = answer
            self.result.set(str(answer))
            self.status.set("Calculation successful")

            self.history.add(expression, answer)

            self.history_list.insert(
                0,
                f"{expression} = {answer}"
            )

            self.just_calculated = True

        except ValueError as error:
            self.result.set("Error")
            self.status.set(str(error))
            self.just_calculated = False

    def get_current_value(self):

        if self.just_calculated:
            return float(self.last_result)

        if self.expression.get().strip():
            return float(calculate(self.expression.get()))

        return float(self.last_result)

    # Memory operations

    def memory_clear(self):
        self.memory.clear()
        self.status.set("Memory cleared")

    def memory_recall(self):

        value = self.memory.recall()

        self.expression.set(
            self.expression.get() + str(value)
        )

        self.just_calculated = False
        self.status.set("Memory recalled")

    def memory_add(self):

        try:
            value = self.get_current_value()
            self.memory.add(value)
            self.status.set("Value added to memory")

        except (ValueError, TypeError):
            self.status.set("Invalid memory input")

    def memory_subtract(self):

        try:
            value = self.get_current_value()
            self.memory.subtract(value)
            self.status.set("Value subtracted from memory")

        except (ValueError, TypeError):
            self.status.set("Invalid memory input")

    # History operations

    def clear_history(self):
        self.history.clear_history()
        self.history_list.delete(0, tk.END)
        self.status.set("History cleared")

    def select_history(self, event):

        selection = self.history_list.curselection()

        if not selection:
            return

        records = self.history.get_history()
        index = selection[0]

        if index < len(records):
            self.expression.set(
                records[index]["expression"]
            )

            self.status.set("History expression loaded")
            self.just_calculated = False

    # Keyboard support

    def bind_keyboard(self):

        self.root.bind("<Key>", self.handle_keyboard)
        self.root.bind("<Return>", lambda event: self.calculate_result())
        self.root.bind("<KP_Enter>", lambda event: self.calculate_result())
        self.root.bind("<BackSpace>", lambda event: self.delete())
        self.root.bind("<Escape>", lambda event: self.clear())

    def handle_keyboard(self, event):

        if event.char in "0123456789.+-*/()%":
            self.button_click(
                event.char.replace("*", "×").replace("/", "÷")
            )


def run_app():
    root = tk.Tk()
    CalcPro(root)
    root.mainloop()
