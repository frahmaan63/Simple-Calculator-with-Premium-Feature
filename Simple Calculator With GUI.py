# Simple Calculator with GUI
# FR's Python Project

import math
import tkinter as tk
from tkinter import messagebox, ttk

REDEEM_CODE = {"ARC63","PHY17","INT13"}
ALTERNATIVE_CODE = {"arc63","phy17","int13"}

def fibonacci_list(n: int) -> list[int]:
    seq = []
    a, b = 0, 1
    for _ in range(max(0, n)):
        seq.append(a)
        a, b = b, a + b
    return seq

def factorial_value(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial Is Not Defined For Negative Numbers.")
    return math.factorial(n)


class CalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Simple Calculator")
        self.root.title("Simple Calculator By FR")
        self.root.geometry("460x520")
        self.root.resizable(False, False)

        self.premium_unlocked = False
        self.status_var = tk.StringVar(value="Status: Basic (Free)")
        self.result_var = tk.StringVar(value="Result: -")

        self._build_ui()

    def _build_ui(self) -> None:
        header = ttk.Frame(self.root, padding=12)
        header.pack(fill="x")

        ttk.Label(header, text="Simple Calculator", font=("Helvetica Neue", 16, "bold")).pack(side="left")
        ttk.Label(header, textvariable=self.status_var, font=("Helvetica Neue", 10)).pack(side="right")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=13, pady=(0, 8))

        self.basic_tab = ttk.Frame(notebook, padding=13)
        self.premium_tab = ttk.Frame(notebook, padding=13)
        self.redeem_tab = ttk.Frame(notebook, padding=13)

        notebook.add(self.basic_tab, text="Basic Calculator")
        notebook.add(self.premium_tab, text="Premium Calculator")
        notebook.add(self.redeem_tab, text="Redeem Premium Code")

        self._build_basic_tab()
        self._build_premium_tab()
        self._build_redeem_tab()

        result_box = ttk.LabelFrame(self.root, text="Results", padding=10)
        result_box.pack(fill="x", padx=12, pady=(0, 12))

        self.output_text = tk.Text(result_box, height=4, width=50, wrap="word", state="disabled")
        self.output_text.pack(fill="x")
        self._set_output("Status : Ready, Input Numbers or Redeem Code To Unlock Premium Calculator")

    def _set_output(self, text: str) -> None:
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", text)
        self.output_text.config(state="disabled")

    def _build_basic_tab(self) -> None:
        ttk.Label(self.basic_tab, text="First Number :").grid(row=0, column=0, sticky="w", pady=4)
        self.num1_entry = ttk.Entry(self.basic_tab, width=24)
        self.num1_entry.grid(row=0, column=1, pady=4, padx=6)

        ttk.Label(self.basic_tab, text="Second Number :").grid(row=1, column=0, sticky="w", pady=4)
        self.num2_entry = ttk.Entry(self.basic_tab, width=24)
        self.num2_entry.grid(row=1, column=1, pady=4, padx=6)

        ttk.Label(self.basic_tab, text="Operator:").grid(row=2, column=0, sticky="nw", pady=8)

        ops_frame = ttk.Frame(self.basic_tab)
        ops_frame.grid(row=2, column=1, sticky="w", pady=6, padx=6)

        operators = ["+", "-", "*", "/", "%", "//"]
        for idx, op in enumerate(operators):
            btn = ttk.Button(ops_frame, text=op, width=6, command=lambda o=op: self._calc_basic(o))
            btn.grid(row=idx // 3, column=idx % 3, padx=3, pady=3)

    def _calc_basic(self, op: str) -> None:
        try:
            a = int(self.num1_entry.get())
            b = int(self.num2_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please Input Valid Numbers!")
            return

        if op in ("/", "%", "//") and b == 0:
            self._set_output("Error, Cannot Divide Or Take Remain Numbers by 0")
            return

        operations = {
            "+": a + b,
            "-": a - b,
            "*": a * b,
            "/": a / b,
            "%": a % b,
            "//": a // b,
        }
        self._set_output(f"{a} {op} {b} = {operations[op]}")

    def _build_premium_tab(self) -> None:
        self.lock_label = ttk.Label(
            self.premium_tab,
            text="Premium Locked : Redeem Valid Code To Unlock Feature",
            foreground="#f11612",
        )
        self.lock_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))

        ttk.Label(self.premium_tab, text="First Number / Angle (degree):").grid(row=1, column=0, sticky="w", pady=4)
        self.prem_a_entry = ttk.Entry(self.premium_tab, width=20)
        self.prem_a_entry.grid(row=1, column=1, pady=4, padx=6)

        ttk.Label(self.premium_tab, text="Second Number / Exponent (For x^y):").grid(row=2, column=0, sticky="w", pady=4)
        self.prem_b_entry = ttk.Entry(self.premium_tab, width=20)
        self.prem_b_entry.grid(row=2, column=1, pady=4, padx=6)

        features = [
            ("Square Root", self._do_sqrt),
            ("Exponent", self._do_pow),
            ("Logarithm", self._do_log10),
            ("Sine", self._do_sin),
            ("Cosine", self._do_cos),
            ("Tangent", self._do_tan),
            ("Fibonacci", self._do_fibonnaci),
            ("Factorial", self._do_factorial),
        ]

        self.premium_buttons: list[ttk.Button] = []
        for idx, (label, handler) in enumerate(features):
            btn = ttk.Button(self.premium_tab, text=label, width=20, command=handler, state="disabled")
            btn.grid(row=3 + idx // 2, column=idx % 2, padx=4, pady=4)
            self.premium_buttons.append(btn)

    def _require_premium(self) -> bool:
        if not self.premium_unlocked:
            messagebox.showwarning("Premium Locked", "Please Redeem A Valid Premium Code First.")
            return False
        return True

    def _do_sqrt(self) -> None:
        if not self._require_premium():
            return
        try:
            x = float(self.prem_a_entry.get())
            if x < 0:
                raise ValueError("Cannot Take Square Root Of A Negative Number")
            self._set_output(f"sqrt({x}) = {math.sqrt(x)}")
        except ValueError as exc:
            messagebox.showerror("Math Error", str(exc))

    def _do_pow(self) -> None:
        if not self._require_premium():
            return
        try:
            a = float(self.prem_a_entry.get())
            b = float(self.prem_b_entry.get())
            self._set_output(f"{a} ** {b} = {a ** b}")
        except ValueError:
            messagebox.showerror("Input Error", "Enter Valid Number In First Number and Second Number Fields")

    def _do_log10(self) -> None:
        if not self._require_premium():
            return
        try:
            x = float(self.prem_a_entry.get())
            if x <= 0:
                raise ValueError("Logarithm Requires A Positive Number.")
            self._set_output(f"log10({x}) = {math.log10(x)}")
        except ValueError as exc:
            messagebox.showerror("Math Error", str(exc))

    def _do_sin(self) -> None:
        if not self._require_premium():
            return
        try:
            deg = float(self.prem_a_entry.get())
            self._set_output(f"sin({deg}°) = {math.sin(math.radians(deg))}")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid angle in degrees.")

    def _do_cos(self) -> None:
        if not self._require_premium():
            return
        try:
            deg = float(self.prem_a_entry.get())
            self._set_output(f"cos({deg}°) = {math.cos(math.radians(deg))}")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid angle in degrees.")

    def _do_tan(self) -> None:
        if not self._require_premium():
            return
        try:
            deg = float(self.prem_a_entry.get())
            self._set_output(f"tan({deg}°) = {math.tan(math.radians(deg))}")
        except ValueError:
            messagebox.showerror("Input Error", "Enter a valid angle in degrees.")

    def _do_fibonnaci(self) -> None:
        if not self._require_premium():
            return
        try:
            n = int(self.prem_a_entry.get())
            seq = fibonacci_list(n)
            self._set_output(f"Fibonacci ({n} terms): " + ", ".join(map(str, seq)))
        except ValueError:
            messagebox.showerror("Input Error", "Enter an integer for the number of terms.")

    def _do_factorial(self) -> None:
        if not self._require_premium():
            return
        try:
            n = int(self.prem_a_entry.get())
            self._set_output(f"{n}! = {factorial_value(n)}")
        except ValueError as exc:
            messagebox.showerror("Input Error", "Please Enter A Valid Integer For Factorial Calculation.\n" + str(exc))

    def _build_redeem_tab(self) -> None:
        ttk.Label(self.redeem_tab, text="Enter Premium Code :").pack(anchor="w", pady=(8, 4))
        self.code_entry = ttk.Entry(self.redeem_tab, width=30)
        self.code_entry.pack(anchor="w", pady=4)

        ttk.Button(self.redeem_tab, text="Redeem", command=self._redeem_code).pack(anchor="w", pady=8)

    def _redeem_code(self) -> None:
        code = self.code_entry.get().strip()
        if code in REDEEM_CODE or code in ALTERNATIVE_CODE:
            self.premium_unlocked = True
            self.status_var.set("Status: Premium")
            self.lock_label.config(text="Premium Feature Unlocked!", foreground="#15803d")
            for btn in self.premium_buttons:
                btn.config(state="normal")
            self._set_output("Code Successfully Redeemed")
            messagebox.showinfo("Success", "Premium Feature Active")
        else:
            self._set_output("Invalid Redeem Code")
            messagebox.showerror("Invalid Code", "Failed! Please Redeem Valid Code")



if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
