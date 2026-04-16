# Personal Finance Tracker CLI

A simple command-line application for tracking personal income and expenses. This tool allows you to add income and expenses, and view your current balance. All data is saved to a local JSON file for persistence.

## What it does

This Personal Finance Tracker CLI helps you manage your finances by logging income and expenses. It calculates your current balance based on all transactions and saves the data to a file called `data.json`. The application is designed to be simple and easy to use, with commands to add income, add expenses, and check your balance.

The problem it solves: Manual tracking of finances can be error-prone and time-consuming. This tool provides a quick way to log transactions and get an instant view of your financial status.

## Installation

1. Ensure you have Python 3.6 or higher installed on your system.
2. Clone or download this repository to your local machine.
3. Navigate to the project directory.
4. (Optional) Create a virtual environment: `python -m venv venv` and activate it.
5. No additional dependencies are required for the core functionality. For testing, install pytest: `pip install pytest`

## Usage

Run the application from the command line using the following syntax:

```
python app.py <command> [arguments]
```

### Commands

- `add-income <amount>`: Add income to your tracker
- `add-expense <amount>`: Add an expense to your tracker
- `balance`: Display the current balance

### Examples

1. Add $500 income:
   ```
   python app.py add-income 500
   ```
   Output: `Added income: $500.00`

2. Add $200 expense:
   ```
   python app.py add-expense 200
   ```
   Output: `Added expense: $200.00`

3. Check balance:
   ```
   python app.py balance
   ```
   Output: `Current balance: $300.00`

4. Add another income and check balance:
   ```
   python app.py add-income 100
   python app.py balance
   ```
   Output: `Current balance: $400.00`

## Running Tests

To run the test suite, use pytest:

```
pytest test_finance.py
```

All tests should pass, covering core functionality like adding transactions, calculating balance, and data persistence.

## Known Limitations

- Amounts must be positive numbers; negative values are not allowed.
- No support for categories or tags for transactions.
- No date filtering or historical balance views.
- Data is stored in plain JSON without encryption.

## Future Ideas

- Add transaction categories (e.g., food, rent, salary)
- Implement date-based filtering and reporting
- Add data export to CSV
- Include a web interface or GUI
- Support for recurring transactions