 # Personal Expenses Tracker

Personal Expenses Tracker is a Python command line interface based program to track your expenses.

#### Video Demo:  <https://youtu.be/c136ioaSdrs>

## Requirements

Tabulate library is needed in order to output database content more elegantly 

```bash
pip install tabulate
```

## Specifications

### project.py

The main file of the project is project.py. This file connects to the expenses.db database using the sqlite3 library. The main function processes command-line arguments with the argparse library and executes the corresponding functions based on the provided arguments.

### Functions

#### `create_transaction(name, category, amount, date, notes)`
- **Input:** 
  - `name` (string)
  - `category` (string)
  - `amount` (float)
  - `date` (date, using the datetime library)
  - `notes` (string)
- **Output:** Returns a tuple containing the transaction information. This tuple is used to add the transaction to the database.

#### `get_monthly_expenses(month)`
- **Input:** `month` (string representing the month, e.g., '10' which represents october)
- **Output:** Returns the expenses made in that month directly from the database and calculates the total spent in dollars.

#### `get_total_expenses()`
- **Input:** None
- **Output:** Returns all the expenses registered directly from the database and calculates the grand total spent in dollars.

### databases.py

This file is a module, imported in project.py to handle database operation.

#### Functions

#### `create_table(cursor)`
- **Input:** `cursor` (database cursor)
- **Side Effect:** Creates a table in the database with columns: `id`, `name`, `category`, `cost`, `date`, and `notes`.

#### `add_expense(cursor, connection, transaction)`
- **Input:** 
  - `cursor` (database cursor)
  - `connection` (database connection)
  - `transaction` (tuple containing the transaction details)
- **Output:** Returns a tuple containing the transaction just made.

#### `monthly_expenses(cursor, month)`
- **Input:** 
  - `cursor` (database cursor)
  - `month` (string representing the month, e.g., '2023-10')
- **Output:** Returns a list of tuples containing all transactions for the given month.

#### `total_expenses(cursor)`
- **Input:** `cursor` (database cursor)
- **Output:** Returns a list of tuples containing all transactions ever registered in the database.

### test_project.py

This file tests the functions of project.py
Please add unit tests for any new features you contribute.

## Usage

To see the available options and arguments for `project.py`, you can use the `-h` or `--help` flag:

Command-line options:

```bash
personal_tracker.py [-h] [-a ADD] [-c CATEGORY] [-i COST] [-n NOTES] [-m MONTHLY_EXPENSES] [-t]
```
Restrictions:
If `-a` is used, `-c`, `-i` are mandatory, while `-n` is optional.
`-m`, `-t` and `-a` cannot be used together.

### Example usage

#### Add an expense:

```bash
python project.py -a "Groceries" -c "Food" -i 50.00 -n "Weekly grocery shopping"
```


#### View monthly expenses:

```bash
python project.py -m 11  # View expenses for November
```

#### View total expenses:

```bash
python project.py -t
```

## Contributing

Pull requests are welcome. For major changes, please open an issue first
to discuss what you would like to change.

Please make sure to update tests as appropriate.

## License

This project is licensed under the [MIT License](./LICENSE.md).