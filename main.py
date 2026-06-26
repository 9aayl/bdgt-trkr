from menu import expense_menu, debt_menu, budget_menu

def main_menu():
    print("-------------------------------\n\tBUDGET TRACKER\n-------------------------------")
    print("MAIN MENU:")
    print("\t1. Expenses")
    print("\t2. Debt")
    print("\t3. Budget")
    print("\t(x to Exit)")


def main():
    print("Budget Tracker Starting...\n")

    while True:
        main_menu()
        choice = input("-> ").lower()

        if choice == "1":
            expense_menu()

        elif choice == "2":
            debt_menu()

        elif choice == "3":
            budget_menu()

        elif choice == "x":
            return

        else:
            print("Invalid Choice! Choose 1-3 or x")

if __name__ == "__main__":
    main()