def displayMenu():
    print("\n********** Main Menu **********")
    print("1. Add Transaction")
    print("2. Delete Transaction")
    print("3. Edit Transaction")
    print("4. Display Transactions")
    print("5. Exit the Program")


def addTransaction(transactionsList):
    transactionKey = int(input("Enter the transaction key to add: "))
    transactionsList.append(transactionKey)
    print("Transaction added successfully.")


def deleteTransaction(transactionsList):
    transactionKey = int(input("Enter the transaction key to delete: "))

    if transactionKey in transactionsList:
        transactionsList.remove(transactionKey)
        print("Transaction deleted successfully.")
    else:
        print("Transaction key not found.")


def editTransaction(transactionsList):
    transactionKey = int(input("Enter the transaction key to edit: "))

    if transactionKey in transactionsList:
        newKey = int(input("Enter the new transaction key: "))
        idx = transactionsList.index(transactionKey)
        transactionsList[idx] = newKey
        print("Transaction updated successfully.")
    else:
        print("Transaction key not found.")


def displayTransactions(transactionsList):
    if not transactionsList:
        print("No transactions to display.")
    else:
        print("Displaying transaction keys list:")
        for transaction in transactionsList:
            print(transaction)


transactions = []

while True:
    displayMenu()

    try:
        choice = int(input("Choose a menu option from 1-5: "))
    except ValueError:
        print("Invalid input. Please enter a number from 1 to 5.")
        continue

    if choice == 1:
        addTransaction(transactions)
    elif choice == 2:
        deleteTransaction(transactions)
    elif choice == 3:
        editTransaction(transactions)
    elif choice == 4:
        displayTransactions(transactions)
    elif choice == 5:
        print("Exiting program.")
        break
    else:
        print("Invalid choice.")
