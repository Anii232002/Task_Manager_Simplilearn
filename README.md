# Personal Expense Tracker

A comprehensive Python application for tracking daily expenses, managing budgets, and maintaining financial records.

## Features

- **Add Expenses**: Record daily expenses with date, category, amount, and description
- **View Expenses**: Display all recorded expenses in a formatted table
- **Budget Management**: Set monthly budgets and track spending against them
- **File Persistence**: Save and load expenses from CSV files
- **Data Validation**: Comprehensive input validation and error handling
- **Interactive Menu**: User-friendly menu-driven interface

## Requirements

- Python 3.6 or higher
- Built-in libraries only (csv, os, datetime, typing)

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Run the application:

```bash
python expense_tracker.py
```

## Usage

### Running the Application

```bash
python expense_tracker.py
```

### Menu Options

1. **Add expense**: Enter a new expense with validation
2. **View expenses**: Display all recorded expenses
3. **Set monthly budget**: Define your monthly spending limit
4. **Track budget**: Compare expenses against your budget
5. **Save expenses**: Manually save data to CSV file
6. **Exit**: Save data and quit the application

### Data Format

Expenses are stored with the following fields:
- **Date**: YYYY-MM-DD format (e.g., 2024-09-18)
- **Category**: Expense category (e.g., Food, Travel, Entertainment)
- **Amount**: Monetary amount as a positive number
- **Description**: Brief description of the expense

### Example Expense Entry

```
Date: 2024-09-18
Category: Food
Amount: 15.50
Description: Lunch with friends
```

## File Structure

```
Task_Manager_Simplilearn/
├── expense_tracker.py      # Main application file
├── expenses.csv           # Data file (created automatically)
├── README.md             # This file
└── demo.py              # Demonstration script
```

## Data Storage

- Expenses are automatically saved to `expenses.csv`
- Data is loaded when the application starts
- CSV format ensures compatibility with spreadsheet applications

## Features in Detail

### Input Validation
- Date format validation (YYYY-MM-DD)
- Numeric validation for amounts
- Required field validation
- Positive amount validation

### Budget Tracking
- Set monthly budget limits
- Real-time expense tracking
- Budget overflow warnings
- Remaining budget calculations
- Percentage usage display

### Error Handling
- Graceful handling of invalid inputs
- File operation error management
- Data corruption protection
- Incomplete entry detection

## Sample Output

```
=================================================
          PERSONAL EXPENSE TRACKER
=================================================
1. Add expense
2. View expenses
3. Set monthly budget
4. Track budget
5. Save expenses
6. Exit
=================================================

--- All Expenses ---
Date         Category        Amount     Description
----------------------------------------------------------------------
2024-09-18   Food           $15.50     Lunch with friends
2024-09-19   Travel         $45.00     Gas for car
2024-09-20   Entertainment  $25.00     Movie tickets
----------------------------------------------------------------------
Total expenses: $85.50 (3 valid entries)

--- Budget Tracking ---
Monthly Budget: $500.00
Total Expenses: $85.50
✓ You have $414.50 left for the month
Budget used: 17.1%
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For questions or issues, please create an issue in the repository.