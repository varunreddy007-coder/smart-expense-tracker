# 💰 Smart Expense Tracker — macOS Edition

A sleek **native-looking macOS desktop app** built entirely with Python's built-in `tkinter` library. No pip installs, no external dependencies — just Python 3 and you're good to go.

---

## ✨ Features

| Feature | Details |
|---------|---------|
| 🖥️ macOS Dark UI | Apple-style dark theme with system colors |
| ➕ Add Expenses | Description, amount, and category with emoji icons |
| 📋 Expense Table | Sortable list with all recorded expenses |
| 🤖 AI Insights | Live spending breakdown + smart budget suggestions |
| 🗑️ Delete | Click a row and delete with one button |
| 💾 Auto-save | All data persisted locally in `expenses.json` |

---

## 🛠️ Requirements

- macOS 10.14+ (Mojave or later)
- Python 3.x (pre-installed on all modern Macs)
- No external packages needed!

---

## 🚀 How to Run

### Option 1 — Terminal (recommended)
```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/smart-expense-tracker-mac.git
cd smart-expense-tracker-mac

# Run directly
python3 expense_tracker.py
```

### Option 2 — Shell script
```bash
bash run.sh
```

---

## 📁 Project Structure

```
smart-expense-tracker-mac/
│
├── expense_tracker.py   # Main app (UI + logic)
├── run.sh               # One-click launcher
├── expenses.json        # Auto-created on first use
└── README.md
```

---

## 🧠 Tech Concepts Used

- **`tkinter`** — Python's built-in GUI toolkit
- **`ttk.Treeview`** — Table widget for expense list
- **`ttk.Combobox`** — Styled dropdown for categories
- **`json` module** — Local data persistence
- **`collections.defaultdict`** — Category aggregation for insights
- **OOP (Class-based design)** — `ExpenseTrackerApp` class encapsulates all UI + logic

---

## 🖼️ UI Design Decisions

- Dark `#1C1C1E` background matches macOS system dark mode
- Apple-green (`#30D158`) and Apple-blue (`#0A84FF`) accents
- `SF Pro` font family for authentic macOS typography
- Flat/relief-less widgets for a modern, borderless look

---

## 🔮 Future Improvements

- [ ] Export to CSV
- [ ] Monthly view with calendar picker
- [ ] Charts using `matplotlib`
- [ ] Menubar integration (native macOS menu)
- [ ] `py2app` packaging as a `.app` bundle

---



## 👤 Author

P.VARUNKUMAR REDDY
