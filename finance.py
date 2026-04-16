import json
import os
from datetime import datetime

class FinanceTracker:
    def __init__(self, data_file='data.json'):
        self.data_file = data_file
        self.transactions = self.load_transactions()

    def load_transactions(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []

    def save_transactions(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.transactions, f, indent=4)

    def add_income(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        transaction = {
            'type': 'income',
            'amount': amount,
            'date': datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        self.save_transactions()

    def add_expense(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        transaction = {
            'type': 'expense',
            'amount': amount,
            'date': datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        self.save_transactions()

import json
import os
from datetime import datetime

class FinanceTracker:
    def __init__(self, data_file='data.json'):
        self.data_file = data_file
        self.transactions = self.load_transactions()

    def load_transactions(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return []

    def save_transactions(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.transactions, f, indent=4)

    def add_income(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        transaction = {
            'type': 'income',
            'amount': amount,
            'date': datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        self.save_transactions()

    def add_expense(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        transaction = {
            'type': 'expense',
            'amount': amount,
            'date': datetime.now().isoformat()
        }
        self.transactions.append(transaction)
        self.save_transactions()

    def get_balance(self):
        balance = 0.0
        for t in self.transactions:
            if t['type'] == 'income':
                balance += t['amount']
            elif t['type'] == 'expense':
                balance -= t['amount']
        return balance

    # Method to get all transactions (for potential future features)
    def get_transactions(self):
        return self.transactions.copy()