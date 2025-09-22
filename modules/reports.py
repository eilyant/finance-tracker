import pandas as pd
from modules import db_manager

def _df_all():
    rows = db_manager.fetch_transactions()
    df = pd.DataFrame(rows, columns=['id', 'type', 'amount', 'category', 'date', 'description'])
    if df.empty:
        return df
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna  (subset=['date'])
    return df

def monthly_summary(month: int, year: int):
    """
    Returns:
      - by_type_category: sum by (type, category)
      - totals: dict with totals (income, expense, savings)
    """
    
    df = _df_all()
    if df.empty:
        return df, {'income': 0, 'expense': 0, 'savings': 0}
    m = df[(df['date'].dt.month == month) & (df['date'].dt.year == year)]
    if m.empty:
        return m, {'income': 0, 'expense': 0, 'savings': 0}
    by_type_category =( m.groupby(['type', 'category'], as_index=True)['amount'].sum()
                       .sort_values(ascending=False))

    
    totals_by_type= m.groupby('type')['amount'].sum().to_dict()
    income = totals_by_type.get('income', 0)
    expense = totals_by_type.get('expense', 0)
    totals = {'income': income, 'expense': expense, 'savings': income - expense}
    return by_type_category, totals
    

def yearly_summary(year: int):
    """
    Returns:
      - by_type: Series → total amount by type ('income'/'expense')
      - by_category_expense: Series → expenses summed by category
      - totals: dict → {'income': ..., 'expense': ..., 'savings': ...}
    """
    df = _df_all()
    if df.empty:
        empty = pd.Series(dtype=float)
        return empty, empty, {"income": 0.0, "expense": 0.0, "savings": 0.0}

    y = df[df["date"].dt.year == year]
    if y.empty:
        empty = pd.Series(dtype=float)
        return empty, empty, {"income": 0.0, "expense": 0.0, "savings": 0.0}

    # ✅ Correct: group by a column, then pick the 'amount' series to sum
    by_type = (
        y.groupby("type")["amount"]
         .sum()
         .sort_values(ascending=False)
    )

    expenses_only = y[y["type"] == "expense"]
    by_cat_expense = (
        expenses_only.groupby("category")["amount"].sum().sort_values(ascending=False)
        if not expenses_only.empty else pd.Series(dtype=float)
    )

    income = float(by_type.get("income", 0.0))
    expense = float(by_type.get("expense", 0.0))
    totals = {"income": income, "expense": expense, "savings": income - expense}

    return by_type, by_cat_expense, totals