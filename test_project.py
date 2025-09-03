from datetime import date
from project import create_transaction, get_monthly_expenses, get_total_expenses


def test_create_transaction():
    # This test passes. Don't touch it anymore.
    assert create_transaction(
        "Book",
        "Education",
        10.00,
        date.today(),
        "The book title is 'Why Nations Fail'") == (
        "Book",
        "Education",
        10.0,
        str(date.today()),
        "The book title is 'Why Nations Fail'")


def test_get_monthly_expenses():
    assert get_monthly_expenses("11") == ([(1,
                                            "Food",
                                            "food",
                                            10.0,
                                            "2024-11-05",
                                            "Paella"),
                                           (2,
                                            "Book",
                                            "education",
                                            25.12,
                                            "2024-11-05",
                                            "Why Nations Fail")],
                                          35.12)


def test_get_total_expenses():
    assert get_total_expenses() == ([(1,
                                      "Food",
                                      "food",
                                      10.0,
                                      "2024-11-05",
                                      "Paella"),
                                     (2,
                                      "Book",
                                      "education",
                                      25.12,
                                      "2024-11-05",
                                      "Why Nations Fail")],
                                    35.12)
