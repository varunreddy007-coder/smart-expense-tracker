"""
Smart Expense Tracker — macOS Edition
======================================
A native-looking macOS desktop app built with tkinter.
No external libraries needed — runs on any Mac with Python 3.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime
from collections import defaultdict

# ── Data file path ──────────────────────────────────────────────────────────
DATA_FILE = os.path.join(os.path.dirname(__file__), "expenses.json")

# ── macOS-style color palette ───────────────────────────────────────────────
COLORS = {
    "bg":           "#1C1C1E",   # macOS dark background
    "surface":      "#2C2C2E",   # card/panel surface
    "surface2":     "#3A3A3C",   # elevated surface
    "accent":       "#30D158",   # Apple green accent
    "accent2":      "#0A84FF",   # Apple blue
    "danger":       "#FF453A",   # Apple red
    "warning":      "#FFD60A",   # Apple yellow
    "text":         "#FFFFFF",
    "text2":        "#EBEBF5", # secondary text (slightly transparent feel)
    "text3":        "#636366",   # muted text
    "border":       "#3A3A3C",
}

CATEGORIES = ["food", "transport", "entertainment", "health", "shopping", "other"]
CATEGORY_ICONS = {
    "food": "🍔", "transport": "🚗", "entertainment": "🎬",
    "health": "💊", "shopping": "🛍️", "other": "📦"
}

# ── JSON helpers ────────────────────────────────────────────────────────────
def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

# ── Main Application Class ──────────────────────────────────────────────────
class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("860x620")
        self.root.minsize(800, 560)
        self.root.configure(bg=COLORS["bg"])

        # Try to set macOS-style title bar
        try:
            self.root.tk.call("::tk::unsupported::MacWindowStyle", "style",
                              self.root._w, "document", "closeBox collapseBox")
        except Exception:
            pass

        self._build_ui()
        self.refresh_list()

    # ── UI Layout ───────────────────────────────────────────────────────────
    def _build_ui(self):
        # ── Top bar ──────────────────────────────────────────────────────
        topbar = tk.Frame(self.root, bg=COLORS["surface"], height=56)
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        tk.Label(topbar, text="💰  Expense Tracker",
                 font=("SF Pro Display", 18, "bold"),
                 bg=COLORS["surface"], fg=COLORS["text"]).pack(side="left", padx=20, pady=12)

        # Total badge
        self.total_label = tk.Label(topbar, text="Total: ₹0.00",
                                    font=("SF Pro Text", 13),
                                    bg=COLORS["accent2"], fg="white",
                                    padx=12, pady=4)
        self.total_label.pack(side="right", padx=20, pady=12)

        # ── Main body ─────────────────────────────────────────────────────
        body = tk.Frame(self.root, bg=COLORS["bg"])
        body.pack(fill="both", expand=True, padx=16, pady=12)

        # Left: input + insights | Right: list
        left = tk.Frame(body, bg=COLORS["bg"], width=290)
        left.pack(side="left", fill="y", padx=(0, 12))
        left.pack_propagate(False)

        right = tk.Frame(body, bg=COLORS["bg"])
        right.pack(side="left", fill="both", expand=True)

        self._build_input_card(left)
        self._build_insights_card(left)
        self._build_list_panel(right)

    def _build_input_card(self, parent):
        card = tk.Frame(parent, bg=COLORS["surface"], pady=16, padx=16)
        card.pack(fill="x", pady=(0, 10))

        tk.Label(card, text="Add Expense", font=("SF Pro Display", 14, "bold"),
                 bg=COLORS["surface"], fg=COLORS["text"]).pack(anchor="w", pady=(0, 12))

        # Description
        self._label(card, "Description")
        self.desc_var = tk.StringVar()
        self._entry(card, self.desc_var)

        # Amount
        self._label(card, "Amount (₹)")
        self.amount_var = tk.StringVar()
        self._entry(card, self.amount_var)

        # Category dropdown
        self._label(card, "Category")
        self.cat_var = tk.StringVar(value="food")
        cat_menu = ttk.Combobox(card, textvariable=self.cat_var,
                                values=[f"{CATEGORY_ICONS[c]}  {c}" for c in CATEGORIES],
                                state="readonly", font=("SF Pro Text", 12))
        cat_menu.pack(fill="x", pady=(0, 14))
        self._style_combobox()
        cat_menu.set(f"{CATEGORY_ICONS['food']}  food")

        # Add button
        add_btn = tk.Button(card, text="＋  Add Expense",
                            font=("SF Pro Text", 13, "bold"),
                            bg=COLORS["accent"], fg="black",
                            relief="flat", cursor="hand2",
                            pady=8, command=self.add_expense)
        add_btn.pack(fill="x")

    def _build_insights_card(self, parent):
        card = tk.Frame(parent, bg=COLORS["surface"], pady=16, padx=16)
        card.pack(fill="both", expand=True)

        tk.Label(card, text="🤖  AI Insights", font=("SF Pro Display", 14, "bold"),
                 bg=COLORS["surface"], fg=COLORS["text"]).pack(anchor="w", pady=(0, 10))

        self.insights_text = tk.Text(card, bg=COLORS["surface2"], fg=COLORS["text2"],
                                     font=("SF Pro Text", 11), relief="flat",
                                     wrap="word", state="disabled",
                                     padx=8, pady=8, height=10)
        self.insights_text.pack(fill="both", expand=True)

        tk.Button(card, text="Refresh Insights",
                  font=("SF Pro Text", 11),
                  bg=COLORS["surface2"], fg=COLORS["text2"],
                  relief="flat", cursor="hand2",
                  pady=5, command=self.show_insights).pack(fill="x", pady=(8, 0))

    def _build_list_panel(self, parent):
        # Header row
        header = tk.Frame(parent, bg=COLORS["bg"])
        header.pack(fill="x", pady=(0, 6))

        tk.Label(header, text="All Expenses", font=("SF Pro Display", 14, "bold"),
                 bg=COLORS["bg"], fg=COLORS["text"]).pack(side="left")

        tk.Button(header, text="🗑  Delete Selected",
                  font=("SF Pro Text", 11),
                  bg=COLORS["danger"], fg="white",
                  relief="flat", cursor="hand2",
                  padx=10, pady=4,
                  command=self.delete_selected).pack(side="right")

        # Treeview table
        cols = ("id", "description", "amount", "category", "date")
        self.tree = ttk.Treeview(parent, columns=cols, show="headings",
                                 selectmode="browse", height=18)

        col_cfg = [
            ("id",          "ID",           45,  "center"),
            ("description", "Description", 200,  "w"),
            ("amount",      "Amount",       90,  "center"),
            ("category",    "Category",    130,  "center"),
            ("date",        "Date & Time", 160,  "center"),
        ]
        for col, heading, width, anchor in col_cfg:
            self.tree.heading(col, text=heading, anchor=anchor)
            self.tree.column(col, width=width, anchor=anchor, minwidth=40)

        self._style_treeview()

        # Scrollbar
        sb = ttk.Scrollbar(parent, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

    # ── Helpers ─────────────────────────────────────────────────────────────
    def _label(self, parent, text):
        tk.Label(parent, text=text, font=("SF Pro Text", 11),
                 bg=COLORS["surface"], fg=COLORS["text3"]).pack(anchor="w", pady=(0, 2))

    def _entry(self, parent, var):
        e = tk.Entry(parent, textvariable=var,
                     font=("SF Pro Text", 13),
                     bg=COLORS["surface2"], fg=COLORS["text"],
                     insertbackground=COLORS["text"],
                     relief="flat", bd=0)
        e.pack(fill="x", ipady=6, pady=(0, 10))

    def _style_combobox(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox",
                        fieldbackground=COLORS["surface2"],
                        background=COLORS["surface2"],
                        foreground=COLORS["text"],
                        arrowcolor=COLORS["text2"],
                        relief="flat")

    def _style_treeview(self):
        style = ttk.Style()
        style.configure("Treeview",
                        background=COLORS["surface"],
                        foreground=COLORS["text"],
                        fieldbackground=COLORS["surface"],
                        rowheight=32,
                        font=("SF Pro Text", 12),
                        borderwidth=0,
                        relief="flat")
        style.configure("Treeview.Heading",
                        background=COLORS["surface2"],
                        foreground=COLORS["text3"],
                        font=("SF Pro Text", 11, "bold"),
                        relief="flat")
        style.map("Treeview",
                  background=[("selected", COLORS["accent2"])],
                  foreground=[("selected", "white")])

    # ── Actions ─────────────────────────────────────────────────────────────
    def add_expense(self):
        desc   = self.desc_var.get().strip()
        amount = self.amount_var.get().strip()
        cat_raw = self.cat_var.get()
        # strip icon prefix: "🍔  food" → "food"
        cat = cat_raw.split()[-1] if cat_raw else "other"

        if not desc:
            messagebox.showwarning("Missing field", "Please enter a description.")
            return
        try:
            amount = round(float(amount), 2)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid amount", "Please enter a positive number.")
            return

        expenses = load_expenses()
        expenses.append({
            "id":          len(expenses) + 1,
            "description": desc,
            "amount":      amount,
            "category":    cat,
            "date":        datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        save_expenses(expenses)

        self.desc_var.set("")
        self.amount_var.set("")
        self.refresh_list()
        self.show_insights()

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Nothing selected", "Click a row first, then delete.")
            return

        item = self.tree.item(selected[0])
        expense_id = int(item["values"][0])

        if not messagebox.askyesno("Confirm", f"Delete expense #{expense_id}?"):
            return

        expenses = load_expenses()
        expenses = [e for e in expenses if e["id"] != expense_id]
        save_expenses(expenses)
        self.refresh_list()
        self.show_insights()

    def refresh_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        expenses = load_expenses()
        total = 0.0

        for e in expenses:
            icon = CATEGORY_ICONS.get(e["category"], "📦")
            self.tree.insert("", "end", values=(
                e["id"],
                e["description"],
                f"₹{e['amount']:.2f}",
                f"{icon} {e['category']}",
                e["date"],
            ))
            total += e["amount"]

        self.total_label.config(text=f"Total: ₹{total:.2f}")
        self.show_insights()

    def show_insights(self):
        expenses = load_expenses()
        self.insights_text.config(state="normal")
        self.insights_text.delete("1.0", "end")

        if not expenses:
            self.insights_text.insert("end", "No expenses yet.\nAdd one to see AI insights! 🚀")
            self.insights_text.config(state="disabled")
            return

        cat_totals = defaultdict(float)
        for e in expenses:
            cat_totals[e["category"]] += e["amount"]

        total = sum(cat_totals.values())
        sorted_cats = sorted(cat_totals.items(), key=lambda x: x[1], reverse=True)

        lines = ["📊 Spending by Category\n"]
        for cat, amt in sorted_cats:
            pct  = (amt / total) * 100
            bar  = "█" * int(pct / 10)
            icon = CATEGORY_ICONS.get(cat, "📦")
            lines.append(f"{icon} {cat:<12} ₹{amt:>7.2f}  {pct:4.1f}%\n   {bar}\n")

        lines.append("\n💡 Suggestions\n")
        top_cat, top_amt = sorted_cats[0]
        lines.append(f"• Highest: {top_cat} (₹{top_amt:.0f})\n")

        if cat_totals.get("food", 0) / total > 0.40:
            lines.append("• Food > 40% — try meal prepping 🥗\n")
        if cat_totals.get("entertainment", 0) / total > 0.20:
            lines.append("• Entertainment > 20% — explore free events 🎭\n")

        avg = total / len(expenses)
        lines.append(f"• Avg per transaction: ₹{avg:.2f}\n")

        if total > 5000:
            lines.append("• ⚠️ Spent over ₹5000 — review your budget!\n")
        else:
            lines.append("• ✅ Total looks healthy!\n")

        self.insights_text.insert("end", "".join(lines))
        self.insights_text.config(state="disabled")


# ── Entry point ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()
