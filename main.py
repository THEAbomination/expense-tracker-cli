import argparse
import os
from Manager import ExpenseManager
from Expense import Expense, ImproperAmount, ImproperDateFormat, ImproperCategory
from Report import ReportGenerator
from Visualize import visulaizer
parser = argparse.ArgumentParser(description="Expense Tracker CLI Project")

subparsers = parser.add_subparsers(dest='command', required=True)

add_parser = subparsers.add_parser('add', help='Add a new expense')


add_parser.add_argument('--amount', type=float, required=True, help='Expense amount')
add_parser.add_argument('--date', type=str, required=True, help='Date and it must be in YYYY_MM_DD format')
add_parser.add_argument('--category', type=str, required=True, help='Expense category')
add_parser.add_argument('--description', type=str, default='', help='Expense description')

view_parser = subparsers.add_parser('view', help='view latest expenses')

view_parser.add_argument('--last', type=int, help='how many of the latest expenses do you want?')
 

summary_parser = subparsers.add_parser('summary', help='get report and summary')

summary_parser.add_argument('--csv', action='store_true', help='Generate expenses.csv file')

summary_parser.add_argument('--txt', action='store_true', help='Generate report.txt file')

summary_parser.add_argument('--excel', action='store_true', help='Generate category .xlsx files')

load_parser = subparsers.add_parser('load', help='load an expense csv file')

load_parser.add_argument('csvfile', type=str, help='Path to CSV file')

clear_parser = subparsers.add_parser('clear', help='Clear all saved expenses')

visualize_parser = subparsers.add_parser('visualize', help='Generate graph.png files for expenses')

                                         


args = parser.parse_args()

if args.command == 'add':
    if os.path.exists("expenses.csv"):
        manager = ExpenseManager.from_csv("expenses.csv")
    else:
        manager = ExpenseManager()
    try:
        expense = Expense(args.amount, args.date, args.category, args.description)
        manager.add_expense(expense)
        manager.save_to_csv()
        print("✅ Expense added.")
    except Exception as e:
        print(f"❌ Error: {e}")
elif args.command == 'view':
    if os.path.exists("expenses.csv"):
        manager = ExpenseManager.from_csv("expenses.csv")
    try:
        report = ReportGenerator(manager)
        if args.last:  
            print(report.show_latest(args.last))
        else:
            print(report.show_latest())  
    except Exception as e:
        print(f"❌ Error: {e}")
elif args.command == 'summary':
    if os.path.exists("expenses.csv"):
        manager = ExpenseManager.from_csv("expenses.csv")
    report = ReportGenerator(manager)
    if args.csv:
        report.to_csv()
    elif args.txt:
        report.to_txt()
    elif args.excel:
        report.to_excel()
elif args.command == 'load':
    try:
        manager = ExpenseManager.from_csv(args.csvfile)
        print(f"✅ Loaded ")
    except Exception as e:
        print(f"❌ Failed to load CSV: {e}")
elif args.command == 'clear':
    try:
        if os.path.exists("expenses.csv"):
            os.remove("expenses.csv")
            print("🗑️ All expenses cleared (expenses.csv deleted).")
        else:
            print("⚠️ No expenses.csv file found to clear.")
    except Exception as e:
        print(f"❌ Failed to clear: {e}")
elif args.command == 'visualize':
    try:
        if os.path.exists("expenses.csv"):
            manager = ExpenseManager.from_csv("expenses.csv")
            visulaizer(manager)
        else:
            print("⚠️ No expenses.csv file found. Add expenses first.")
    except Exception as e:
        print(f"❌ Failed to visualize: {e}")
