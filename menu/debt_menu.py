def debt_menu():
    while True:
        print("\nVIEW DEBT:")
        print("\ta. Balances")
        print("\tb. Payments")
        print("m to Main Menu or x to Exit")

        b_choice = input("->").lower()

        if b_choice == "a":
            print("Balances")
        elif b_choice == "b":
            print("Payments")
        elif b_choice == "m":
            break
        elif b_choice == "x":
            return
        else:
            print("Invalid choice! Choose a-b or m | x")