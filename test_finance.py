import pytest
import os
import json
from finance import FinanceTracker

@pytest.fixture
def tracker(tmp_path):
    data_file = tmp_path / "test_data.json"
    return FinanceTracker(str(data_file))

def test_add_income(tracker):
    tracker.add_income(100.0)
    assert tracker.get_balance() == 100.0

def test_add_expense(tracker):
    tracker.add_expense(50.0)
    assert tracker.get_balance() == -50.0

def test_balance_with_multiple_transactions(tracker):
    tracker.add_income(200.0)
    tracker.add_expense(50.0)
    tracker.add_income(100.0)
    assert tracker.get_balance() == 250.0

def test_save_and_load(tracker):
    tracker.add_income(300.0)
    tracker.add_expense(100.0)
    # Create new tracker to load from file
    new_tracker = FinanceTracker(tracker.data_file)
    assert new_tracker.get_balance() == 200.0

def test_invalid_amount_income(tracker):
    with pytest.raises(ValueError):
        tracker.add_income(-10.0)

def test_invalid_amount_expense(tracker):
    with pytest.raises(ValueError):
        tracker.add_expense(0.0)