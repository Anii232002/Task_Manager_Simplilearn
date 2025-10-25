"""
Personal Expense Tracker
A comprehensive application to track daily expenses, categorize them, 
and manage monthly budgets with file persistence.
"""

import csv
import os
from datetime import datetime
from typing import List, Dict, Optional


class ExpenseTracker:
    """Main class for the Personal Expense Tracker application."""
    
    def __init__(self, csv_file: str = "expenses.csv"):
        """
        Initialize the expense tracker.
        
        Args:
            csv_file (str): Name of the CSV file to store expenses
        """
        self.expenses: List[Dict[str, str]] = []
        self.csv_file = csv_file
        self.monthly_budget: Optional[float] = None
        self.load_expenses()
    
    def add_expense(self) -> None:
        """
        Add a new expense by prompting user for details.
        Validates input and stores expense as a dictionary.
        """
        print("\n--- Add New Expense ---")
        
        # Get date with validation
        while True:
            date_str = input("Enter the date (YYYY-MM-DD): ").strip()
            if self._validate_date(date_str):
                break
            print("Invalid date format. Please use YYYY-MM-DD format.")
        
        # Get category
        category = input("Enter the category (e.g., Food, Travel, Entertainment): ").strip()
        while not category:
            category = input("Category cannot be empty. Please enter a category: ").strip()
        
        # Get amount with validation
        while True:
            try:
                amount = float(input("Enter the amount spent: $"))
                if amount < 0:
                    print("Amount cannot be negative. Please enter a positive amount.")
                    continue
                break
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
        
        # Get description
        description = input("Enter a brief description: ").strip()
        while not description:
            description = input("Description cannot be empty. Please enter a description: ").strip()
        
        # Create expense dictionary
        expense = {
            'date': date_str,
            'category': category,
            'amount': amount,
            'description': description
        }
        
        # Add to expenses list
        self.expenses.append(expense)
        print(f"✓ Expense added successfully: ${amount:.2f} for {category}")
    
    def view_expenses(self) -> None:
        """
        Display all stored expenses with proper formatting.
        Validates data before displaying and handles incomplete entries.
        """
        print("\n--- All Expenses ---")
        
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        
        print(f"{'Date':<12} {'Category':<15} {'Amount':<10} {'Description':<30}")
        print("-" * 70)
        
        total_amount = 0
        valid_expenses = 0
        
        for i, expense in enumerate(self.expenses, 1):
            # Validate expense data
            if not self._validate_expense_data(expense):
                print(f"Entry {i}: Incomplete data - skipping")
                continue
            
            try:
                amount = float(expense['amount'])
                total_amount += amount
                valid_expenses += 1
                
                print(f"{expense['date']:<12} {expense['category']:<15} "
                      f"${amount:<9.2f} {expense['description']:<30}")
            except (ValueError, KeyError) as e:
                print(f"Entry {i}: Invalid data format - {e}")
        
        print("-" * 70)
        print(f"Total expenses: ${total_amount:.2f} ({valid_expenses} valid entries)")
    
    def set_budget(self) -> None:
        """
        Allow user to set a monthly budget.
        """
        print("\n--- Set Monthly Budget ---")
        
        while True:
            try:
                budget = float(input("Enter your monthly budget: $"))
                if budget < 0:
                    print("Budget cannot be negative. Please enter a positive amount.")
                    continue
                self.monthly_budget = budget
                print(f"✓ Monthly budget set to ${budget:.2f}")
                break
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
    
    def track_budget(self) -> None:
        """
        Calculate total expenses and compare with monthly budget.
        Display warnings or remaining balance.
        """
        print("\n--- Budget Tracking ---")
        
        if self.monthly_budget is None:
            print("No monthly budget set. Please set a budget first.")
            return
        
        total_expenses = self._calculate_total_expenses()
        remaining_budget = self.monthly_budget - total_expenses
        
        print(f"Monthly Budget: ${self.monthly_budget:.2f}")
        print(f"Total Expenses: ${total_expenses:.2f}")
        
        if total_expenses > self.monthly_budget:
            overspend = total_expenses - self.monthly_budget
            print(f"⚠️  WARNING: You have exceeded your budget by ${overspend:.2f}!")
        else:
            print(f"✓ You have ${remaining_budget:.2f} left for the month")
        
        # Calculate percentage of budget used
        budget_percentage = (total_expenses / self.monthly_budget) * 100
        print(f"Budget used: {budget_percentage:.1f}%")
    
    def save_expenses(self) -> None:
        """
        Save all expenses to a CSV file.
        Each row contains date, category, amount, and description.
        """
        try:
            with open(self.csv_file, 'w', newline='', encoding='utf-8') as file:
                fieldnames = ['date', 'category', 'amount', 'description']
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                
                # Write header
                writer.writeheader()
                
                # Write expenses
                for expense in self.expenses:
                    if self._validate_expense_data(expense):
                        writer.writerow(expense)
            
            print(f"✓ Expenses saved successfully to {self.csv_file}")
        
        except Exception as e:
            print(f"Error saving expenses: {e}")
    
    def load_expenses(self) -> None:
        """
        Load expenses from CSV file when program starts.
        Reads saved data and loads it back into the expenses list.
        """
        if not os.path.exists(self.csv_file):
            print(f"No existing expense file found. Starting fresh.")
            return
        
        try:
            with open(self.csv_file, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                loaded_expenses = []
                
                for row in reader:
                    if self._validate_expense_data(row):
                        # Convert amount to float for internal storage but keep as string for CSV
                        expense = {
                            'date': row['date'],
                            'category': row['category'],
                            'amount': float(row['amount']),
                            'description': row['description']
                        }
                        loaded_expenses.append(expense)
                
                self.expenses = loaded_expenses
                print(f"✓ Loaded {len(self.expenses)} expenses from {self.csv_file}")
        
        except Exception as e:
            print(f"Error loading expenses: {e}")
            self.expenses = []
    
    def display_menu(self) -> None:
        """
        Display the interactive menu with all available options.
        """
        print("\n" + "="*50)
        print("          PERSONAL EXPENSE TRACKER")
        print("="*50)
        print("1. Add expense")
        print("2. View expenses")
        print("3. Set monthly budget")
        print("4. Track budget")
        print("5. Save expenses")
        print("6. Exit")
        print("="*50)
    
    def run(self) -> None:
        """
        Main program loop with interactive menu.
        Handles user input and calls appropriate functions.
        """
        print("Welcome to Personal Expense Tracker!")
        
        while True:
            self.display_menu()
            
            try:
                choice = input("Enter your choice (1-6): ").strip()
                
                if choice == '1':
                    self.add_expense()
                elif choice == '2':
                    self.view_expenses()
                elif choice == '3':
                    self.set_budget()
                elif choice == '4':
                    self.track_budget()
                elif choice == '5':
                    self.save_expenses()
                elif choice == '6':
                    print("\nSaving expenses before exit...")
                    self.save_expenses()
                    print("Thank you for using Personal Expense Tracker!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            
            except KeyboardInterrupt:
                print("\n\nProgram interrupted. Saving expenses...")
                self.save_expenses()
                print("Goodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}")
    
    def _validate_date(self, date_str: str) -> bool:
        """
        Validate date format (YYYY-MM-DD).
        
        Args:
            date_str (str): Date string to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            return True
        except ValueError:
            return False
    
    def _validate_expense_data(self, expense: Dict) -> bool:
        """
        Validate that expense dictionary has all required fields.
        
        Args:
            expense (Dict): Expense dictionary to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        required_fields = ['date', 'category', 'amount', 'description']
        
        for field in required_fields:
            if field not in expense or not str(expense[field]).strip():
                return False
        
        # Additional validation for amount
        try:
            float(expense['amount'])
        except (ValueError, TypeError):
            return False
        
        return True
    
    def _calculate_total_expenses(self) -> float:
        """
        Calculate the total amount of all valid expenses.
        
        Returns:
            float: Total expenses amount
        """
        total = 0
        for expense in self.expenses:
            if self._validate_expense_data(expense):
                try:
                    total += float(expense['amount'])
                except (ValueError, TypeError):
                    continue
        return total


def main():
    """
    Main function to run the Personal Expense Tracker application.
    """
    tracker = ExpenseTracker()
    tracker.run()


if __name__ == "__main__":
    main()