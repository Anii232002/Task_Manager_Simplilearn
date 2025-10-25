"""
Demonstration script for Personal Expense Tracker
This script shows how to use the ExpenseTracker class programmatically.
"""

from expense_tracker import ExpenseTracker
import os


def demo_expense_tracker():
    """
    Demonstrate the functionality of the Personal Expense Tracker.
    """
    print("=== Personal Expense Tracker Demo ===\n")
    
    # Create a demo tracker with a different CSV file
    demo_tracker = ExpenseTracker("demo_expenses.csv")
    
    # Clear existing demo data
    demo_tracker.expenses = []
    
    print("1. Adding sample expenses...")
    
    # Add sample expenses programmatically
    sample_expenses = [
        {
            'date': '2024-09-18',
            'category': 'Food',
            'amount': 15.50,
            'description': 'Lunch with friends'
        },
        {
            'date': '2024-09-19',
            'category': 'Travel',
            'amount': 45.00,
            'description': 'Gas for car'
        },
        {
            'date': '2024-09-20',
            'category': 'Entertainment',
            'amount': 25.00,
            'description': 'Movie tickets'
        },
        {
            'date': '2024-09-21',
            'category': 'Food',
            'amount': 32.75,
            'description': 'Grocery shopping'
        },
        {
            'date': '2024-09-22',
            'category': 'Utilities',
            'amount': 120.00,
            'description': 'Electricity bill'
        }
    ]
    
    for expense in sample_expenses:
        demo_tracker.expenses.append(expense)
        print(f"✓ Added: ${expense['amount']:.2f} for {expense['category']}")
    
    print(f"\nTotal expenses added: {len(sample_expenses)}")
    
    print("\n" + "="*60)
    print("2. Viewing all expenses...")
    demo_tracker.view_expenses()
    
    print("\n" + "="*60)
    print("3. Setting monthly budget...")
    demo_tracker.monthly_budget = 500.00
    print(f"✓ Monthly budget set to ${demo_tracker.monthly_budget:.2f}")
    
    print("\n" + "="*60)
    print("4. Tracking budget...")
    demo_tracker.track_budget()
    
    print("\n" + "="*60)
    print("5. Saving expenses to file...")
    demo_tracker.save_expenses()
    
    print("\n" + "="*60)
    print("6. Testing budget overflow scenario...")
    
    # Add an expensive item to demonstrate budget overflow
    expensive_expense = {
        'date': '2024-09-23',
        'category': 'Electronics',
        'amount': 299.99,
        'description': 'New smartphone'
    }
    demo_tracker.expenses.append(expensive_expense)
    print(f"✓ Added expensive item: ${expensive_expense['amount']:.2f}")
    
    demo_tracker.track_budget()
    
    print("\n" + "="*60)
    print("7. Demonstrating data validation...")
    
    # Test invalid expense data
    invalid_expenses = [
        {'date': '', 'category': 'Food', 'amount': 10.0, 'description': 'Test'},
        {'date': '2024-09-24', 'category': '', 'amount': 15.0, 'description': 'Test'},
        {'date': '2024-09-24', 'category': 'Food', 'amount': 'invalid', 'description': 'Test'},
        {'date': '2024-09-24', 'category': 'Food', 'amount': 20.0, 'description': ''}
    ]
    
    print("Testing invalid expense entries:")
    for i, invalid_expense in enumerate(invalid_expenses, 1):
        # Test validation by checking required fields manually
        required_fields = ['date', 'category', 'amount', 'description']
        is_valid = True
        
        for field in required_fields:
            if field not in invalid_expense or not str(invalid_expense[field]).strip():
                is_valid = False
                break
        
        if is_valid:
            try:
                float(invalid_expense['amount'])
            except (ValueError, TypeError):
                is_valid = False
        
        print(f"Entry {i}: {'Valid' if is_valid else 'Invalid'} - {invalid_expense}")
    
    print("\n" + "="*60)
    print("8. Final expense summary...")
    demo_tracker.view_expenses()
    
    print("\n" + "="*60)
    print("Demo completed successfully!")
    print(f"Demo data saved to: {demo_tracker.csv_file}")
    
    # Clean up demo file (optional)
    cleanup = input("\nDelete demo file? (y/n): ").lower().strip()
    if cleanup == 'y':
        try:
            os.remove(demo_tracker.csv_file)
            print("✓ Demo file deleted")
        except FileNotFoundError:
            print("Demo file not found")
        except (OSError, IOError) as e:
            print(f"Error deleting demo file: {e}")


def interactive_demo():
    """
    Run an interactive demo where user can see the menu but with guided steps.
    """
    print("\n=== Interactive Demo Mode ===")
    print("This will show you the actual application interface.")
    print("Follow the prompts to see how the application works.\n")
    
    input("Press Enter to start the interactive demo...")
    
    # Create a demo tracker
    demo_tracker = ExpenseTracker("interactive_demo.csv")
    
    # Add one sample expense
    sample_expense = {
        'date': '2024-09-18',
        'category': 'Food',
        'amount': 12.50,
        'description': 'Coffee and pastry'
    }
    demo_tracker.expenses.append(sample_expense)
    demo_tracker.monthly_budget = 300.0
    
    print("Sample data loaded. You can now explore the application.")
    print("Try options 2 (View expenses) and 4 (Track budget) to see existing data.")
    print("Feel free to add new expenses or modify the budget.")
    print("Type 6 to exit when you're done exploring.\n")
    
    # Run the actual application
    demo_tracker.run()
    
    # Clean up
    try:
        os.remove("interactive_demo.csv")
    except (OSError, FileNotFoundError):
        pass


if __name__ == "__main__":
    print("Personal Expense Tracker Demonstration")
    print("Choose demo mode:")
    print("1. Automated demo (shows all features)")
    print("2. Interactive demo (try the app yourself)")
    print("3. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            demo_expense_tracker()
            break
        elif choice == '2':
            interactive_demo()
            break
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")