#
expenses = []   # list of expenses in dictionary form
print("Welcome to Expense Tracker :")

while True:
    print("\n=== MENU ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Amount")
    print("4. Exit")

    choice = int(input("Please enter your choice: "))

    # 1. Add Expense
    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter the category (food, car, travel, books): ")
        description = input("All detail dedo: ")
        amount = float(input("Enter the amount: "))

        new_expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(new_expense)
        print("\nDONE BRO. Expense added successfully!")

    # 2. View all expenses
    elif choice == 2:
        if len(expenses) == 0:
            print("NO EXPENSE ADDED. Pehle kharcha karo.")
        else:
            print("\n=== Ye Aapka Saara Expense ===")
            count = 1
            for eachkharcha in expenses:
                print(f"{count}. {eachkharcha['category']} - {eachkharcha['description']} - Rs {eachkharcha['amount']}")
                count += 1

    # 3. View total spending
    elif choice == 3:
        total = 0
        for eachkharcha in expenses:
            total += eachkharcha["amount"]
        print("\nTotal Amount =", total)

    # 4. Exit
    elif choice == 4:
        print("Thank you! Aapne hamara system use kiya.")
        break

    else:
        print("Invalid choice. Try again.")






        #code 
        expenses = []   # list of expenses in dictionary form
print("Welcome to Expense Tracker :")

while True:
    print("\n=== MENU ===")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Amount")
    print("4. Exit")

    choice = int(input("Please enter your choice: "))

    # 1. Add Expense
    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter the category (food, car, travel, books): ")
        description = input("enter all detail: ")
        amount = float(input("Enter the amount: "))

        new_expenses= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append[new_expenses]
        print("\nDONE BRO. Expense added successfully!")

    # 2. View all expenses
    elif choice == 2:
        if len(expenses) == 0:
            print("NO EXPENSE ADDED. Pehle kharcha karo.")
        else:
            print("\n=== Ye Aapka Saara Expense ===")
            count = 1
            for eachkharcha in expenses:
                print(f"{count}. {eachkharcha['category']} - {eachkharcha['description']} - Rs {eachkharcha['amount']}")
                count += 1

    # 3. View total spending
    elif choice == 3:
        total = 0
        for eachkharcha in expenses:
            total += eachkharcha["amount"]
        print("\nTotal Amount =", total)

    # 4. Exit
    elif choice == 4:
        print("Thank you! Aapne hamara system use kiya.")
        break

    else:
        print("Invalid choice. Try again.")





















 
