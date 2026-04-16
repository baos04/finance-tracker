#!/usr/bin/env python3
import argparse
from finance import FinanceTracker

def main():
    parser = argparse.ArgumentParser(description='Personal Finance Tracker CLI')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add income
    income_parser = subparsers.add_parser('add-income', help='Add income')
    income_parser.add_argument('amount', type=float, help='Income amount')

    # Add expense
    expense_parser = subparsers.add_parser('add-expense', help='Add expense')
    expense_parser.add_argument('amount', type=float, help='Expense amount')

    # Balance
    balance_parser = subparsers.add_parser('balance', help='Show current balance')

    args = parser.parse_args()

    tracker = FinanceTracker()

    if args.command == 'add-income':
        try:
            tracker.add_income(args.amount)
            print(f"Added income: ${args.amount:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
    elif args.command == 'add-expense':
        try:
            tracker.add_expense(args.amount)
            print(f"Added expense: ${args.amount:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
    elif args.command == 'balance':
        balance = tracker.get_balance()
        print(f"Current balance: ${balance:.2f}")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()