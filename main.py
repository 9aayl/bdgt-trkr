from sheet_service import get_sheet_data
from config import SHEET_NAME, EXPENSES_WKSH
from insights import monthly_spending, average_monthly_spending,forecast_next_month, total_spent, spending_by_category, largest_expense


def main():
    print("Budget Tracker Starting...\n")

    df_expenses = get_sheet_data(sheet_name=SHEET_NAME, worksheet_name=EXPENSES_WKSH)

    print("EXPENSES SHEET:\n", df_expenses.head())

    print("\nMONTHLY TOTAL EXPENSES:\n", monthly_spending(df_expenses))

    print("\n3-MONTH AVERAGE: $", average_monthly_spending(df_expenses, months=3))
    print("6-MONTH AVERAGE: $", average_monthly_spending(df_expenses, months=6))
    print("NEXT MONTH FORECAST: $", forecast_next_month(df_expenses))

    print("\nTOTAL SPENT SINCE JUNE 2023: $", total_spent(df_expenses))

    print("\nSPENDING BY CATEGORY:\n", spending_by_category(df_expenses))

    print("\nLARGEST EXPENSE:\n", largest_expense(df_expenses))

if __name__ == "__main__":
    main()