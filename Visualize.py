from Manager import ExpenseManager
import pandas as pd
import matplotlib.pyplot as plt

def visulaizer(manager):
    fig1, ax1 = plt.subplots(figsize=(12, 8))
    df = manager.to_df()

    df.groupby('Date')['Amount'].sum().plot(ax=ax1, color='crimson', marker='o', linestyle='-')
    ax1.set_title("Daily Expenses", fontsize=16)
    ax1.set_xlabel("Date", fontsize=12)
    ax1.set_ylabel("Total Amount Spent", fontsize=12)
    ax1.grid(True, linestyle='--', alpha=0.6)
    plt.xticks(rotation=45) 
    plt.tight_layout() 
    plt.savefig('reports/daily_expense_line.png')
    plt.close(fig1)
    fig2, ax2 = plt.subplots(figsize=(12, 8))
    df.groupby('Category')['Amount'].sum().plot(ax=ax2, kind='bar', color='green' )
    ax2.set_title("Expenses by Category", fontsize=16)
    ax2.set_xlabel("Category", fontsize=12)
    ax2.set_ylabel("Total Amount Spent", fontsize=12)
    ax2.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('reports/category_spending_bar.png')
    plt.close(fig2)