from expense import Expense
from storage import Storage

storage = Storage()

def create_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD): ")

    expense = Expense(amount, category, description, date)
    return expense

def load_expenses():
    try:
        expenses = storage.load_expenses()
    except FileNotFoundError:
        print("No expense file found yet.")
        return
    except Exception:
        print("Error loading expenses.")
        return

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(expense.amount, expense.category, expense.description, expense.date)


def monthly_summary():
    expenses = storage.load_expenses()

    month = input("Enter month (YYYY-MM): ")

    total = 0

    for expense in expenses:
        if expense.date.startswith(month):
            total += expense.amount

    print("Total Expenses:", total)
while True:
    print("Welcome! Choose from the menu below:")
    print("1. Save Expense")
    print("2. Read Previous Expenses")
    print("3. Monthly Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
       try:
           expense = create_expense()
           expenses = storage.load_expenses()
           expenses.append(expense)
           storage.save_expenses(expenses)
           print("Expense saved successfully!")
       except FileNotFoundError:
           storage.save_expenses([expense])
           print("Expense saved successfully!")
       except ValueError:
           print("Amount must be a valid number.")
       except Exception:
           print("Error saving expense.")
      

    elif choice == "2":
       load_expenses()
       

    elif choice == "3":
        try:
            monthly_summary()
        except FileNotFoundError:
            print("No expense file found yet.")
        except Exception:
            print("Error generating summary.")

    elif choice == "4":
       print("Goodbye!")
       break

    else:
       print("Invalid choice. Please try again.")