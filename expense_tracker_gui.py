import math
import tkinter as tk
from datetime import date, datetime
from tkinter import messagebox, ttk

# Income ka kitna percent har category ka budget hai
BUDGET_PERCENT = {
    "food": 15,
    "travel": 10,
    "entertainment": 5,
    "others": 30,
    "books": 10,
}


class ExpenseTracker:
    """Sirf data aur calculation. Yahan koi GUI code nahi hai."""

    def __init__(self, income=50000):
        self.income = income
        self.expenses = []  # har expense ek dictionary hai

    def set_income(self, text):
        self.income = self.to_positive_number(text, "income")

    def add_expense(self, amount, category, day, note):
        amount = self.to_positive_number(amount, "amount")
        if category not in BUDGET_PERCENT:
            raise ValueError("Please category select karo.")
        day = day.strip()
        try:
            if len(day) != 10:
                raise ValueError
            datetime.strptime(day, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date YYYY-MM-DD form mein likho, jaise 2026-12-01.")
        self.expenses.append(
            {"amount": amount, "category": category, "date": day, "note": note.strip()}
        )

    def to_positive_number(self, text, name):
        try:
            number = float(text)
        except ValueError:
            raise ValueError(f"Invalid {name}! Sirf number likho.")
        if not math.isfinite(number) or number <= 0:
            raise ValueError(f"Invalid {name}! 0 se bada number likho.")
        return number

    def budget(self, category):
        return self.income * BUDGET_PERCENT[category] / 100

    def spent(self, category):
        return sum(e["amount"] for e in self.expenses if e["category"] == category)

    def total_spent(self):
        return sum(e["amount"] for e in self.expenses)

    def savings(self):
        return self.income - self.total_spent()

    def status(self, category):
        spent = self.spent(category)
        budget = self.budget(category)
        if spent > budget:
            return "OVER BUDGET"
        if spent >= budget * 0.85:
            return "ALERT: Bahut kharcha"
        if spent >= budget * 0.50:
            return "In control"
        return "Stable"


class App:
    """Window, buttons aur tables."""

    def __init__(self, root):
        self.root = root
        self.tracker = ExpenseTracker()
        root.title("Personal Expense Tracker")
        root.geometry("820x640")
        root.minsize(760, 600)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Title.TLabel", font=("Arial", 18, "bold"))
        style.configure("Big.TLabel", font=("Arial", 12, "bold"))

        main = ttk.Frame(root, padding=15)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Personal Expense Tracker", style="Title.TLabel").pack()

        self.summary = ttk.Label(main, style="Big.TLabel")
        self.summary.pack(pady=8)

        self.make_income_box(main)
        self.make_expense_box(main)
        self.make_tables(main)
        self.refresh()

    def make_income_box(self, parent):
        box = ttk.LabelFrame(parent, text="Monthly Income", padding=10)
        box.pack(fill="x", pady=5)
        self.income_entry = ttk.Entry(box, width=20)
        self.income_entry.insert(0, "50000")
        self.income_entry.pack(side="left")
        ttk.Button(box, text="Save Income", command=self.save_income).pack(
            side="left", padx=10
        )

    def make_expense_box(self, parent):
        box = ttk.LabelFrame(parent, text="Add Expense", padding=10)
        box.pack(fill="x", pady=5)

        for column, text in enumerate(["Amount", "Category", "Date (YYYY-MM-DD)", "Note"]):
            ttk.Label(box, text=text).grid(row=0, column=column, sticky="w", padx=5)

        self.amount_entry = ttk.Entry(box, width=12)
        self.category_box = ttk.Combobox(
            box, values=list(BUDGET_PERCENT), state="readonly", width=15
        )
        self.category_box.current(0)
        self.date_entry = ttk.Entry(box, width=18)
        self.date_entry.insert(0, date.today().isoformat())
        self.note_entry = ttk.Entry(box, width=25)

        widgets = [self.amount_entry, self.category_box, self.date_entry, self.note_entry]
        for column, widget in enumerate(widgets):
            widget.grid(row=1, column=column, sticky="ew", padx=5, pady=3)
        box.columnconfigure(3, weight=1)

        ttk.Button(box, text="Add Expense", command=self.save_expense).grid(
            row=2, column=0, columnspan=4, pady=(8, 0)
        )

    def make_tables(self, parent):
        tabs = ttk.Notebook(parent)
        tabs.pack(fill="both", expand=True, pady=8)

        self.expense_table = self.make_table(
            tabs, "View Expenses", ["Date", "Category", "Amount", "Note"]
        )
        self.budget_table = self.make_table(
            tabs, "Budget Status", ["Category", "Budget", "Spent", "Status"]
        )
        self.budget_table.tag_configure("over", background="#f8c9c9")
        self.budget_table.tag_configure("alert", background="#ffe8a3")

        ttk.Button(parent, text="Exit", command=self.root.destroy).pack(anchor="e")

    def make_table(self, tabs, title, columns):
        frame = ttk.Frame(tabs)
        tabs.add(frame, text=title)
        table = ttk.Treeview(frame, columns=columns, show="headings", height=8)
        for name in columns:
            table.heading(name, text=name)
            table.column(name, width=150, anchor="center")
        scroll = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scroll.set)
        table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return table

    def save_income(self):
        try:
            self.tracker.set_income(self.income_entry.get())
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return
        self.refresh()
        messagebox.showinfo("Done", "Income save ho gayi!")

    def save_expense(self):
        category = self.category_box.get()
        try:
            self.tracker.add_expense(
                self.amount_entry.get(),
                category,
                self.date_entry.get(),
                self.note_entry.get(),
            )
        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return
        self.amount_entry.delete(0, "end")
        self.note_entry.delete(0, "end")
        self.refresh()

        status = self.tracker.status(category)
        if status.startswith(("OVER", "ALERT")):
            messagebox.showwarning("Budget Warning", f"{category.title()}: {status}")
        else:
            messagebox.showinfo("Done", "Successfully added!")

    def refresh(self):
        t = self.tracker
        self.summary.config(
            text=f"Income: Rs {t.income:,.2f}   |   Expenses: Rs {t.total_spent():,.2f}"
            f"   |   Savings: Rs {t.savings():,.2f}"
        )

        self.expense_table.delete(*self.expense_table.get_children())
        for e in t.expenses:
            self.expense_table.insert(
                "", "end",
                values=(e["date"], e["category"], f"{e['amount']:,.2f}", e["note"]),
            )

        self.budget_table.delete(*self.budget_table.get_children())
        for category in BUDGET_PERCENT:
            status = t.status(category)
            tag = "over" if status.startswith("OVER") else (
                "alert" if status.startswith("ALERT") else ""
            )
            self.budget_table.insert(
                "", "end",
                values=(category, f"{t.budget(category):,.2f}",
                        f"{t.spent(category):,.2f}", status),
                tags=(tag,),
            )


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
