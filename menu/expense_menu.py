from sheet_service import get_sheet_data
from config import SHEET_NAME, EXPENSES_WKSH
from insights import (spending_by_month, monthly_spending, yearly_spending, custom_spending, total_spent, spending_by_category,largest_expense, average_monthly_spending, forecast_next_month)

df_expenses = get_sheet_data(sheet_name=SHEET_NAME, worksheet_name=EXPENSES_WKSH)

def sum_menu():
    while True:
        print("\nSUM BY:")
        print("\t1. Month")
        print("\t2. Year")
        print("\t3. Custom")
        print("\t4. All")
        print("(p to Previous Menu | m to Main Menu | x to Exit)")

        a_choice = input("->").lower()

        if a_choice == "1": #same mm
            month = input("Show specific month? (n will show all months)\ny/n: ")

            if month == "y":
                months = ["January", "February", "March", "April", "May", "June",
                                "July", "August", "September", "October", "November", "December"]

                month_spec = input("Enter month (ex: January or Jan): ").strip().lower() #1-12 = Jan-Dec
                matches = [month for month in months if month.lower().startswith(month_spec)]

                if len(matches) == 1:
                    month_spec = matches[0]
                elif len(matches) > 1:
                    print(f"\n`{month_spec}` matches multiple months: {', '.join(matches)}")
                    continue
                else:
                    print("\nInvalid month.")
                    continue

                print(f"\n{month_spec.upper()} EXPENSES:")
                print(spending_by_month(df_expenses, month_spec))

            if month == "n":
                print("\nALL MONTHLY EXPENSES:\n", monthly_spending(df_expenses))

        elif a_choice == "2": #yyyy
            print("\nYEARLY TOTAL EXPENSES:\n", yearly_spending(df_expenses))

        elif a_choice == "3": #mm/yyyy-mm/yyyy
            print("\nCUSTOM RANGE (mm/dd/yyyy):")
            range1 = input("Start date: ")
            range2 = input("End date: ")

            print(f"\nTOTAL FROM {range1} TO {range2}: $", custom_spending(df_expenses, range1, range2))

        elif a_choice == "4": #all
            print("\nTOTAL SPENT SINCE JUNE 2023: $", total_spent(df_expenses), "\n")

        elif a_choice == "p":
            break

        elif a_choice == "m":
            return "main"

        elif a_choice == "x":
            return "exit"

        else:
            print("\nInvalid choice!\nChoose 1-4 or m | x.")


def expense_menu():
    while True:
        print("\nVIEW EXPENSES:")
        print("\t1. Sum")
        print("\t2. Category")
        print("\t3. Largest")
        print("\t4. Forecast")
        print("(m to Main Menu | x to Exit)")

        choice = input("->").lower()

        if choice == "1": #total
            result = sum_menu()
            if result == "main":
                break
            if result == "exit":
                return "exit"

        elif choice == "2": #category
            print("\nTOTAL SPENDING BY CATEGORY:\n", spending_by_category(df_expenses))

        elif choice == "3": #largest
            print("\nLARGEST EXPENSE:\n", largest_expense(df_expenses))

        elif choice == "4": #forecast
            print("\n3-MONTH AVERAGE: $", average_monthly_spending(df_expenses, months=3))
            print("6-MONTH AVERAGE: $", average_monthly_spending(df_expenses, months=6))
            print("NEXT MONTH FORECAST: $", forecast_next_month(df_expenses))

        elif choice == "p":
            break

        elif choice == "m":
            return "main"

        elif choice == "x":
            return "exit"

        else:
            print("\nInvalid choice!\nChoose a-d or p | m | x.")