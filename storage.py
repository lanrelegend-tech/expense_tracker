import json
from expense import Expense

class Storage:
    def save_expenses(self, expenses):
        with open("expenses.json", "w") as file:
            expense_data = []

            for expense in expenses:
                expense_data.append(expense.to_dict())

            json.dump(expense_data, file)

    def load_expenses(self):
        with open("expenses.json", "r") as file:
            data = json.load(file)
        
            expenses = []

            for item in data:
                expense = Expense(
                    item["amount"],
                    item["category"],
                    item["description"],
                    item["date"]
                )
                expenses.append(expense)

            return expenses