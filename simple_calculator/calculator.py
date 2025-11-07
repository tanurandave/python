import tkinter as tk
from tkinter import ttk

# Simple Calculator using tkinter
# Supports: +, -, *, /, clear, keyboard input

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Calculator")
        self.resizable(False, False)
        self._create_widgets()

    def _create_widgets(self):
        self.display_var = tk.StringVar()
        entry = ttk.Entry(self, textvariable=self.display_var, font=(None, 18), justify='right')
        entry.grid(row=0, column=0, columnspan=4, sticky='nsew', padx=5, pady=5)
        entry.focus_set()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
        ]

        for (text, row, col) in buttons:
            action = (lambda char=text: self._on_button_click(char))
            b = ttk.Button(self, text=text, command=action)
            b.grid(row=row, column=col, sticky='nsew', padx=3, pady=3)

        eq = ttk.Button(self, text='=', command=self._calculate)
        eq.grid(row=5, column=0, columnspan=4, sticky='nsew', padx=3, pady=3)

        # Configure grid weights
        for i in range(6):
            self.rowconfigure(i, weight=1)
        for j in range(4):
            self.columnconfigure(j, weight=1)

        # Key bindings
        self.bind('<Return>', lambda e: self._calculate())
        self.bind('<KP_Enter>', lambda e: self._calculate())
        for ch in '0123456789.+-*/':
            self.bind(ch, lambda e, c=ch: self._on_button_click(c))
        self.bind('<BackSpace>', lambda e: self._backspace())
        self.bind('c', lambda e: self._clear())
        self.bind('C', lambda e: self._clear())

    def _on_button_click(self, char):
        if char == 'C':
            self._clear()
            return
        current = self.display_var.get()
        self.display_var.set(current + char)

    def _clear(self):
        self.display_var.set('')

    def _backspace(self):
        current = self.display_var.get()
        self.display_var.set(current[:-1])

    def _calculate(self):
        expr = self.display_var.get()
        if not expr.strip():
            return
        try:
            # Evaluate safely: allow only digits, operators and dot
            if any(c not in '0123456789.+-*/() ' for c in expr):
                raise ValueError('Invalid character in expression')
            result = eval(expr, {'__builtins__': None}, {})
            self.display_var.set(str(result))
        except Exception as e:
            self.display_var.set('Error')

if __name__ == '__main__':
    app = Calculator()
    app.mainloop()
