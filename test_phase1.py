from modules import db_manager, tracker

# Initialize database
db_manager.init_db()

# Add some transactions
tracker.add_income(1000, "Salary", "2025-09-21", "Monthly paycheck")
tracker.add_expense(150, "Food", "2025-09-21", "Groceries")


# Fetch and print all transactions
transactions = tracker.get_transactions()
print(transactions)
