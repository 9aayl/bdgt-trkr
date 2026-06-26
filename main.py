import sys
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
            result = expense_menu()
            if result == "exit":
                return sys.exit("Exiting...")

        elif choice == "2":
            result = debt_menu()
            if result == "exit":
                return sys.exit("Exiting...")

        elif choice == "3":
            result = budget_menu()
            if result == "exit":
                return sys.exit("Exiting...")

        elif choice == "x":
            return sys.exit("Exiting...")

        else:
            print("Invalid Choice! Choose 1-3 or x")

if __name__ == "__main__":
    main()