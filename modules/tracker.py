from modules import db_manager

def add_income(amount, category, date, description=None):
    db_manager.add_transaction('income', amount, category, date, description)    

def add_expense(amount, category, date, description=None):
    db_manager.add_transaction('expense', amount, category, date, description)

def get_transactions():
    return db_manager.fetch_transactions()  

