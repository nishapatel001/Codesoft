import tkinter as tk
from tkinter import messagebox


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Basic Calculator")
        self.root.resizable(False, False)

        self.expression = ""

        self.display_var = tk.StringVar(value="0")
        self.display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Segoe UI", 20),
            justify="right",
            bd=8,
            relief=tk.GROOVE,
            state="readonly",
            readonlybackground="white",
        )
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

        self._build_buttons()
        self._configure_grid()

    def _configure_grid(self) -> None:
        for i in range(1, 6):
            self.root.rowconfigure(i, weight=1)
        for j in range(4):
            self.root.columnconfigure(j, weight=1)

    def _build_buttons(self) -> None:
        def btn(text: str, row: int, col: int, cmd) -> None:
            tk.Button(
                self.root, text=text, font=("Segoe UI", 14), command=cmd, width=5, height=2
            ).grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        btn("C", 1, 0, self.clear)
        btn("⌫", 1, 1, self.backspace)
        btn("/", 1, 2, lambda: self.add_symbol("/"))
        btn("*", 1, 3, lambda: self.add_symbol("*"))

        btn("7", 2, 0, lambda: self.add_symbol("7"))
        btn("8", 2, 1, lambda: self.add_symbol("8"))
        btn("9", 2, 2, lambda: self.add_symbol("9"))
        btn("-", 2, 3, lambda: self.add_symbol("-"))

        btn("4", 3, 0, lambda: self.add_symbol("4"))
        btn("5", 3, 1, lambda: self.add_symbol("5"))
        btn("6", 3, 2, lambda: self.add_symbol("6"))
        btn("+", 3, 3, lambda: self.add_symbol("+"))

        btn("1", 4, 0, lambda: self.add_symbol("1"))
        btn("2", 4, 1, lambda: self.add_symbol("2"))
        btn("3", 4, 2, lambda: self.add_symbol("3"))
        btn("=", 4, 3, self.evaluate)

        btn("0", 5, 0, lambda: self.add_symbol("0"))
        btn(".", 5, 1, lambda: self.add_symbol("."))
        btn("(", 5, 2, lambda: self.add_symbol("("))
        btn(")", 5, 3, lambda: self.add_symbol(")"))

    def clear(self) -> None:
        self.expression = ""
        self._update_display("0")

    def backspace(self) -> None:
        self.expression = self.expression[:-1]
        self._update_display(self.expression or "0")

    def add_symbol(self, symbol: str) -> None:
        self.expression += symbol
        self._update_display(self.expression)

    def evaluate(self) -> None:
        try:
            # Safe evaluation of basic math using Python's eval with limited globals/locals
            result = eval(self.expression, {"__builtins__": {}}, {})
            self.expression = str(result)
            self._update_display(self.expression)
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero.")
        except Exception:
            messagebox.showerror("Error", "Invalid expression.")

    def _update_display(self, text: str) -> None:
        self.display_var.set(text)


def main() -> None:
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()


