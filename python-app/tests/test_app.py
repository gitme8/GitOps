
from payment_app.app import calculate_total


def test_calculate_total():
    assert calculate_total(100, 5) == 500
