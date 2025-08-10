Expense Tracker CLI
A powerful and easy-to-use command-line tool for tracking, managing, and analyzing your personal expenses.

This tool allows you to log daily expenditures, view spending history, and generate insightful reports and visualizations directly from your terminal.

Features
Log Expenses: Quickly add new expenses with details like amount, date, category, and description.

View History: Display a list of your most recent transactions.

Detailed Reports: Generate expense summaries in various formats:

Plain text (.txt) with totals and breakdowns.

Spreadsheet (.xlsx) files, neatly organized by category.

Raw data export to .csv.

Data Visualization: Create charts to visualize your spending patterns, including daily spending trends and category-wise breakdowns.

Flexible Data Management: Load expenses from an external .csv file or clear all existing data to start fresh.

How to Run the App
Prerequisites
Python 3.x

Pip (Python package installer)

Installation
Clone the repository:

git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
cd YOUR_REPOSITORY_NAME

(Replace YOUR_USERNAME and YOUR_REPOSITORY_NAME with your actual GitHub details)

Install required packages:
This project uses a few Python libraries to function. Install them using pip:

pip install pandas matplotlib openpyxl

Example CLI Usage
All commands are run from the terminal in the project's root directory.

1. Add a New Expense
Use the add command to log a new transaction.

python main.py add --amount 12.50 --date "2025-07-01" --category "food" --description "Lunch at cafe"

✅ Expense added.

2. View Recent Expenses
Use the view command to see a summary of your latest expenses. By default, it shows the last 10.

# View the last 5 expenses
python main.py view --last 5

3. Generate Reports and Summaries
Use the summary command with a format flag (--txt, --excel, or --csv).

# Generate a text summary named report.txt
python main.py summary --txt

# Generate an Excel file for each expense category (e.g., food.xlsx)
python main.py summary --excel

4. Visualize Your Spending
Use the visualize command to generate graphs in a reports/ directory.

python main.py visualize

This will create two files:

reports/daily_expense_line.png

reports/category_spending_bar.png

5. Load Expenses from a File
Use the load command to import data from an existing CSV file.

python main.py load path/to/your/expenses.csv

6. Clear All Data
Use the clear command to delete the expenses.csv file and start over.

python main.py clear

🗑️ All expenses cleared (expenses.csv deleted).

Screenshots of Output
![Screenshots of Output](reports/screenshots/csv_output.png)

Text Report (report.txt)
![Text Report](reports/screenshots/txt_output.png)

Daily Expense Visualization
![Daily Expense Visualization](reports/screenshots/daily_expense_line.png)

Category Spending Visualization
![Category Spending Visualization](reports/screenshots/category_spending_bar.png)