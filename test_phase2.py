from modules import db_manager, tracker, reports

# Setup
db_manager.init_db()

# Sample data (comment out after first run to avoid duplicates)
tracker.add_income(1000, "Salary", "2025-09-21", "Monthly paycheck")
tracker.add_expense(150, "Food", "2025-09-21", "Groceries")
tracker.add_expense(50, "Transport", "2025-09-21", "Metro pass")
tracker.add_expense(600, "Rent", "2025-09-01", "September rent")

# Monthly summary (September 2025)
by_tc, totals = reports.monthly_summary(9, 2025)
print("\n=== Monthly (09/2025): by type & category ===")
print(by_tc)
print("Totals:", totals)

# Yearly summary (2025)
by_type, by_cat_expense, y_totals = reports.yearly_summary(2025)
print("\n=== Yearly (2025): by type ===")
print(by_type)
print("\n=== Yearly (2025): expenses by category ===")
print(by_cat_expense)
print("Totals:", y_totals)
