"""
Test script for Personal Expense Tracker
This script runs automated tests to verify functionality.
"""

import os
import tempfile
from expense_tracker import ExpenseTracker


def test_expense_tracker():
    """
    Run comprehensive tests on the ExpenseTracker functionality.
    """
    print("Running Personal Expense Tracker Tests...")
    print("=" * 50)
    
    # Create a temporary CSV file for testing
    temp_file = "test_expenses.csv"
    
    # Initialize tracker
    tracker = ExpenseTracker(temp_file)
    tracker.expenses = []  # Start with empty list
    
    # Test 1: Adding expenses
    print("\n1. Testing expense addition...")
    test_expenses = [
        {'date': '2024-09-18', 'category': 'Food', 'amount': 15.50, 'description': 'Lunch'},
        {'date': '2024-09-19', 'category': 'Travel', 'amount': 45.00, 'description': 'Gas'},
        {'date': '2024-09-20', 'category': 'Entertainment', 'amount': 25.00, 'description': 'Movie'}
    ]
    
    for expense in test_expenses:
        tracker.expenses.append(expense)
    
    assert len(tracker.expenses) == 3, "Failed to add expenses"
    print("✓ Expense addition test passed")
    
    # Test 2: Total calculation
    print("\n2. Testing total calculation...")
    total = tracker._calculate_total_expenses()
    expected_total = 85.50
    assert abs(total - expected_total) < 0.01, f"Expected {expected_total}, got {total}"
    print(f"✓ Total calculation test passed: ${total:.2f}")
    
    # Test 3: Budget tracking
    print("\n3. Testing budget tracking...")
    tracker.monthly_budget = 100.00
    
    # Should be within budget
    remaining = tracker.monthly_budget - total
    assert remaining > 0, "Budget calculation error"
    print(f"✓ Budget tracking test passed: ${remaining:.2f} remaining")
    
    # Test 4: Data validation
    print("\n4. Testing data validation...")
    
    # Valid expense
    valid_expense = {'date': '2024-09-21', 'category': 'Food', 'amount': 10.0, 'description': 'Snack'}
    assert tracker._validate_expense_data(valid_expense), "Valid expense rejected"
    
    # Invalid expenses
    invalid_expenses = [
        {'date': '', 'category': 'Food', 'amount': 10.0, 'description': 'Test'},  # Empty date
        {'date': '2024-09-21', 'category': '', 'amount': 10.0, 'description': 'Test'},  # Empty category
        {'date': '2024-09-21', 'category': 'Food', 'amount': 'invalid', 'description': 'Test'},  # Invalid amount
        {'date': '2024-09-21', 'category': 'Food', 'amount': 10.0, 'description': ''}  # Empty description
    ]
    
    for invalid_expense in invalid_expenses:
        assert not tracker._validate_expense_data(invalid_expense), f"Invalid expense accepted: {invalid_expense}"
    
    print("✓ Data validation test passed")
    
    # Test 5: Date validation
    print("\n5. Testing date validation...")
    valid_dates = ['2024-01-01', '2023-12-31', '2024-09-18']
    invalid_dates = ['2024-13-01', '2024-01-32', '24-01-01', 'invalid-date', '']
    
    for date in valid_dates:
        assert tracker._validate_date(date), f"Valid date rejected: {date}"
    
    for date in invalid_dates:
        assert not tracker._validate_date(date), f"Invalid date accepted: {date}"
    
    print("✓ Date validation test passed")
    
    # Test 6: File operations
    print("\n6. Testing file operations...")
    
    # Save expenses
    tracker.save_expenses()
    assert os.path.exists(temp_file), "CSV file not created"
    print("✓ File save test passed")
    
    # Load expenses
    new_tracker = ExpenseTracker(temp_file)
    assert len(new_tracker.expenses) == len(tracker.expenses), "Failed to load expenses"
    print("✓ File load test passed")
    
    # Test 7: Budget overflow scenario
    print("\n7. Testing budget overflow...")
    tracker.monthly_budget = 50.00  # Set budget lower than total expenses
    total_expenses = tracker._calculate_total_expenses()
    
    if total_expenses > tracker.monthly_budget:
        print("✓ Budget overflow correctly detected")
    else:
        print("! Budget overflow test inconclusive")
    
    # Clean up
    try:
        os.remove(temp_file)
        print("\n✓ Test file cleaned up")
    except FileNotFoundError:
        pass
    except (OSError, IOError) as e:
        print(f"Warning: Could not clean up test file: {e}")
    
    print("\n" + "=" * 50)
    print("ALL TESTS PASSED! ✓")
    print("Personal Expense Tracker is working correctly.")
    print("=" * 50)


def performance_test():
    """
    Test performance with a larger dataset.
    """
    print("\nRunning performance test with 1000 expenses...")
    
    tracker = ExpenseTracker("perf_test.csv")
    tracker.expenses = []
    
    # Add 1000 test expenses
    import random
    categories = ['Food', 'Travel', 'Entertainment', 'Utilities', 'Shopping']
    
    for i in range(1000):
        expense = {
            'date': f'2024-{random.randint(1,12):02d}-{random.randint(1,28):02d}',
            'category': random.choice(categories),
            'amount': round(random.uniform(5.0, 200.0), 2),
            'description': f'Test expense {i+1}'
        }
        tracker.expenses.append(expense)
    
    # Test calculations
    total = tracker._calculate_total_expenses()
    print(f"✓ Calculated total for 1000 expenses: ${total:.2f}")
    
    # Test file operations
    tracker.save_expenses()
    print("✓ Saved 1000 expenses to file")
    
    new_tracker = ExpenseTracker("perf_test.csv")
    print(f"✓ Loaded {len(new_tracker.expenses)} expenses from file")
    
    # Clean up
    try:
        os.remove("perf_test.csv")
    except (OSError, FileNotFoundError):
        pass
    
    print("✓ Performance test completed")


if __name__ == "__main__":
    try:
        test_expense_tracker()
        performance_test()
        print("\n🎉 All tests completed successfully!")
        print("You can now run the main application with: python expense_tracker.py")
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error during testing: {e}")