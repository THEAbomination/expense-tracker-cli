import pandas as pd
import datetime
import openpyxl
from Manager import ExpenseManager
class ReportGenerator:
    def __init__(self, manager):
        self.df = manager.to_df()
        self.df['Date'] = pd.to_datetime(self.df['Date'], format="%Y_%m_%d")
    def total_expenses(self):
        return self.df['Amount'].sum()
    def categorical_expenses(self):
        a = self.df.groupby('Category')['Amount'].sum()
        lines = [f"  {i}: {j:.2f}" for i, j in a.items()]
        return "\n".join(lines)
    def daily_avg_expense(self):
        b = self.df.groupby(self.df['Date'].dt.date)['Amount'].sum()
        return b.mean()
    def to_txt(self):
        with open('report.txt', 'w') as file:
            file.write(f"Total Expenses: {self.total_expenses():.2f}\n")
            file.write("By Category:\n")
            file.write(f"{self.categorical_expenses()}\n")
            file.write(f"Daily Average: {self.daily_avg_expense():.2f}\n")
    def to_csv(self):
        return self.df.to_csv('expences.csv', index=False)
    def to_excel(self):
        c = self.df.groupby('Category')
        for i, j in c:
            file_name = f'{i}.xlsx'
            j.to_excel(file_name, index=False)
    def show_latest(self, a=10):
        return self.df.tail(a)