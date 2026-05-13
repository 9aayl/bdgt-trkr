import pandas as pd

def clean_amt(df):
    df = df.copy()

    df["amount"] = (
        df["amount"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    return df

#analysis: misc
def spending_by_category(df):
    df = clean_amt(df)
    group = df.groupby("category")["amount"].sum().sort_values(ascending=False)

    group.name = None
    return group.to_string()

def largest_expense(df):
    df = clean_amt(df)
    largest = df.sort_values("amount", ascending=False).iloc[0]
    date = pd.to_datetime(largest["date"], errors="coerce").strftime("%m/%d/%Y")

    formatted = (f"{date} | "
        f"{largest['category']} | "
        f"{largest['subcategory']} | "
        f"${largest['amount']:.2f}")
    return formatted

def total_spent(df):
    df = clean_amt(df)
    return round(df["amount"].sum(), 2)

#analysis: month
def numeric_monthly(df):
    df = clean_amt(df)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    curr_month = pd.Timestamp.today().to_period("M")
    df = df[df["date"].dt.to_period("M") <= curr_month]

    monthly = df.groupby(df["date"].dt.to_period("M"))["amount"].sum().sort_index()
    return monthly

def monthly_spending(df):
    monthly = numeric_monthly(df)
    line = []

    for month, amount in monthly.items():
        formatted = month.strftime("%m/%Y")
        line.append(f"{formatted}: ${amount: .2f}")
    return "\n".join(line)

def average_monthly_spending(df, months=6):
    monthly = numeric_monthly(df)
    recent = monthly.tail(months)
    return round(recent.mean(), 2)

#analysis: forecast
def forecast_next_month(df):
    monthly = numeric_monthly(df)
    if len(monthly) == 0:
        return 0
    avg_3 = monthly.tail(3).mean()
    avg_6 = monthly.tail(6).mean()
    forecast = (avg_3 + avg_6) / 2

    return round(forecast, 2)
