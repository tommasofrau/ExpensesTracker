import sqlite3


def connect(database: str):
    connection = sqlite3.connect(database)
    cursor = connection.cursor()
    return cursor, connection


def create_table(cursor):
    """
    This function ensures the table exists when the program is executed.
    """
    cursor.execute("""CREATE TABLE IF NOT EXISTS
            transactions(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                cost FLOAT NOT NULL,
                date NUMERIC,
                notes TEXT
                )""")


def add_expense(cursor, connection, transaction: tuple) -> tuple:
    cursor.execute(
        """INSERT INTO transactions (name, category, cost, date, notes) VALUES (?,?,?,?,?)""",
        transaction)
    connection.commit()
    cursor.execute("SELECT * FROM transactions ORDER BY id DESC LIMIT 1")
    return cursor.fetchone()


def monthly_expenses(cursor, month: str) -> list:
    cursor.execute(
        """SELECT * FROM transactions WHERE strftime('%m', date) = ?""", (month,))
    return cursor.fetchall()


def total_expenses(cursor) -> list:
    cursor.execute(
        """SELECT * FROM transactions""")
    return cursor.fetchall()
