from datetime import datetime
import numpy as np
class ImproperAmount(Exception):
    pass
class ImproperDateFormat(Exception):
    pass
class ImproperCategory(Exception):
    pass

class Expense:
    categories = {'food', 'transport', 'utilities', 'entertainment', 'drinks', 'education'}
    def __init__(self, amount, datec, category, description):
        if amount <= 0:
            raise ImproperAmount('amount value cannot be negetive')
        for fmt in ("%Y_%m_%d", "%Y-%m-%d"):
            try:
                self.datec = datetime.strptime(datec, fmt)
                break
            except ValueError:
                continue
        else:
            raise ImproperDateFormat('Date format must be YYYY_MM_DD or YYYY-MM-DD')
        self.amount = amount
        if category not in self.categories:
            raise ImproperCategory("This category doesn't exist if you wish you could add this new category")
        self.category = category
        self.description = description
    def add_category(self, c):
        self.categories.add(c)
    def to_dict(self):
        return {'Date': self.datec.strftime("%Y_%m_%d"), 'Category': self.category, 'Amount': self.amount, 'Description': self.description}
    

