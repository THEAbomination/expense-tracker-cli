import pandas as pd
from datetime import datetime
from Expense import Expense
class ExpenseManager:
    def __init__(self):
        self.expenses = []
    def add_expense(self, expense):
        self.expenses.append(expense)
    def to_df(self):
        return pd.DataFrame(e.to_dict() for e in self.expenses)
    def save_to_csv(self, filename='expenses.csv'):
        df = self.to_df()
        df.to_csv(filename, index=False)
    @classmethod
    def from_csv(cls, filepath):
        df = pd.read_csv(filepath)  
        manager = cls()
        for i, j in df.iterrows():
            expense = Expense(j['Amount'], j['Date'], j['Category'], j.get('Description', ''))
            manager.expenses.append(expense)
        return manager

