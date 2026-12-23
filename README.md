# Bank Management System

A Python-based banking application that supports role-based authentication, customer management and basic banking transactions through a command-line interface.

## Current Version — V1.1

Refactored the existing single-file application into a modular architecture to improve code readability, maintainability, reusability and testability.

## Features

### Admin Module
- Admin authentication
- Add new customers
- Prevent duplicate account numbers
- View all customers
- View individual customer details

### Customer Module
- Customer authentication
- Check account balance
- Deposit money
- Withdraw money
- Insufficient balance validation
- Invalid transaction amount validation

## Project Structure

| File | Responsibility |
|---|---|
| main.py | Application entry point and main menu |
| config.py | Application configuration |
| database.py | In-memory customer data storage |
| auth.py | Admin and customer authentication |
| admin.py | Customer management operations |
| user.py | Customer panel and user interaction |
| transactions.py | Banking business logic |

## Technologies Used

- Python 3
- Git
- GitHub
- Visual Studio Code

## Concepts Implemented

- Modular programming
- Separation of concerns
- DRY principle
- Function parameters and return values
- Dictionary-based data management
- Python modules and imports
- Separation of business logic from user interaction

## How to Run

1. Open the project folder in a terminal.
2. Ensure Python 3 is installed.
3. Run the application using:

   `python main.py`

## Version History

| Version | Description |
|---|---|
| V1.0 | Basic single-file banking application |
| V1.1 | Modular architecture and function-based refactoring |

## Current Limitations

- Customer data is stored temporarily in memory.
- Passwords are stored in plain text for demonstration purposes.
- Exception handling for non-numeric inputs is pending.
- The application is intended for educational purposes.

## Future Enhancements

- Exception handling and input validation
- Persistent data storage
- Object-oriented programming
- Transaction history and money transfers
- Database integration
- Secure authentication
- REST API development
- Web-based user interface