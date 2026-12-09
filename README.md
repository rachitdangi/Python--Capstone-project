# 💰 Personal Expense Tracker GUI

A Python-based **Personal Expense Tracker** application built using Tkinter. It helps users manage monthly income, record daily expenses, monitor category-wise budgets, and track savings through a simple graphical user interface.

## 🚀 Features

- **Monthly Income Management:** Set and update monthly income.
- **Add Expenses:** Record expenses with amount, category, date, and notes.
- **Category-wise Budgeting:** Automatically allocate budgets based on income.
- **Expense Tracking:** View all recorded expenses in a table.
- **Budget Monitoring:** Track spending against category budgets.
- **Budget Alerts:** Get warnings when spending reaches 85% of the budget or exceeds it.
- **Savings Calculation:** Automatically calculate remaining savings.
- **Input Validation:** Prevent invalid amounts and date formats.
- **User-Friendly GUI:** Simple interface built with Tkinter.

## 🛠️ Technologies Used

- Python 3
- Tkinter
- ttk (Themed Tkinter Widgets)
- Math Module
- Datetime Module

## 📊 Budget Allocation

The application distributes monthly income across five expense categories.

| Category | Budget Allocation |
|---|---:|
| Food | 15% |
| Travel | 10% |
| Entertainment | 5% |
| Others | 30% |
| Books | 10% |

## 📁 Project Structure

```text
Expense-Tracker/
│
├── expense_tracker_gui.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Expense-Tracker
```

### 3. Run the Application

```bash
python3 expense_tracker_gui.py
```

## 🖥️ How to Use

1. Run the Python application.
2. Enter your monthly income.
3. Click **Save Income**.
4. Enter the expense amount.
5. Select an expense category.
6. Enter the date in `YYYY-MM-DD` format.
7. Add an optional note.
8. Click **Add Expense**.
9. View recorded expenses in the **View Expenses** tab.
10. Monitor category-wise spending in the **Budget Status** tab.

## 🧮 Calculations

- **Category Budget:** Monthly Income × Budget Percentage / 100
- **Total Expenses:** Sum of all recorded expenses
- **Savings:** Monthly Income − Total Expenses

## 🔔 Budget Status

The application provides four spending statuses:

| Status | Meaning |
|---|---|
| Stable | Spending is below 50% of budget |
| In control | Spending is between 50% and 85% |
| Alert: High Spending | Spending reaches 85% of budget |
| Over Budget | Spending exceeds allocated budget |

## 🎯 Project Objective

The main objective of this project is to develop a simple desktop application that demonstrates Python programming concepts, object-oriented programming, GUI development, input validation, data handling, and mathematical calculations.

## 🔮 Future Improvements

- Save expenses permanently using SQLite.
- Add monthly and yearly expense reports.
- Include graphical spending charts.
- Add expense editing and deletion.
- Export reports to CSV or PDF.

## 👨‍💻 Author

**Rachit Dangi**

B.Tech CSE (AI & ML) Student  
K.R. Mangalam University

---

⭐ If you find this project useful, consider giving it a star!
