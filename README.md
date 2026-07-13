# Expense Tracker — Project 2 (DecodeLabs Industrial Training Kit)

A command-line Expense Tracker built in Python. This is **Project 2** of
the DecodeLabs Python Programming track (Batch 2026), focused on
mastering **math operations** and the **Accumulator Pattern**
(`total += new_expense`).

## Features

- ➕ Enter expenses one at a time; the running total updates live
- 🛡️ Defensive coding — invalid (non-numeric) input is caught instead of
  crashing the program (`try` / `except ValueError`)
- 🔑 Sentinel value (`done` / `quit` / `exit` / `q`) gracefully ends the
  input loop — no infinite loops
- 📋 View a full expense log with notes and timestamps
- 🧹 Clear the log (with a confirmation prompt)
- 💾 Automatic save/load using a local `expenses.json` file, so your
  spending log survives between runs

## Requirements

- Python 3.8 or higher
- No external dependencies (uses only the Python standard library)

## Getting Started

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd expense-tracker-project
   ```

2. Run the app:
   ```bash
   python expense_tracker.py
   ```

3. Choose **1** to start entering expenses. Type a number (e.g. `100`,
   `50.50`) at each prompt, or type `done` to stop and see your total.

## Running in VS Code

1. Open this folder in VS Code (`File > Open Folder...`).
2. Make sure the Python extension is installed.
3. Open `expense_tracker.py` and click **Run Python File** (▶️) in the
   top-right corner, or run it from the integrated terminal:
   ```bash
   python expense_tracker.py
   ```

## Project Structure

```
expense-tracker-project/
├── expense_tracker.py  # Main application
├── expenses.json         # Auto-generated data file (created on first run)
├── requirements.txt      # Dependency list (empty — stdlib only)
├── .gitignore
└── README.md
```

## How It Works

The app follows the **IPO model** (Input → Process → Output):

- **Input**: the user types an expense amount as a string.
- **Process**: the string is validated and converted with `float()`
  (garbage in = garbage out otherwise), then added to a running `total`
  using the **Accumulator Pattern**:
  ```python
  total += new_expense
  ```
  Critically, `total` is initialized **outside** the loop — if it were
  reset inside the loop, every new expense would overwrite the previous
  total instead of accumulating ("Iteration Amnesia").
- **Output**: the final total is displayed, decoupled from the
  accumulation logic itself.

Because Python variables live in volatile memory (RAM), the expense log
is serialized to `expenses.json` on disk after every change, so nothing
is lost when the program exits.

## Pushing to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Project 2 - Expense Tracker"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

---
Built as part of the DecodeLabs Industrial Training Kit — Python Programming, Batch 2026.
